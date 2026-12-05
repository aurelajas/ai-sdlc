"""Portable local evidence checks. Run from participant project root."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import os

ROOT = Path.cwd().resolve()
STATE = ROOT / ".sdlc/state.json"
MANAGED = {"docs/business-requirements.md","docs/requirements.md","docs/design.md","docs/implementation-plan.md","docs/decisions.md","docs/approvals.md","docs/qa-report.md","docs/review.md","docs/release-readiness.md","docs/release-notes.md","CHANGELOG.md"}
PHASES = {"requirements","design","planning","development","qa","release"}

def inside(rel):
    p = (ROOT / rel).resolve()
    if not p.is_relative_to(ROOT):
        raise ValueError("Path outside workspace")
    return p

def digest(rel):
    return hashlib.sha256(inside(rel).read_bytes()).hexdigest()

def load():
    s = json.loads(STATE.read_text(encoding="utf-8"))
    required = {"schema_version","toolkit_revision","repository","base_branch","phase","step","status","current_ticket","rework_rounds","questions","requirements","tickets","approvals","test_runs","reviews","qa","defects","pull_requests","release","blockers"}
    if not required <= s.keys() or s["schema_version"] != 1 or s["phase"] not in PHASES:
        raise ValueError("Invalid state structure/version/phase")
    if s["toolkit_revision"] in ("","UNSET") or not re.fullmatch(r"[^/\s]+/[^/\s]+", s["repository"]):
        raise ValueError("Set toolkit revision and repository identity")
    if not isinstance(s["step"],int) or s["step"]<0 or not isinstance(s["rework_rounds"],int) or not 0<=s["rework_rounds"]<=2 or s["status"] not in {"paused","running","blocked","complete"}:
        raise ValueError("Invalid workflow position")
    for k in ("questions","requirements","tickets","test_runs","reviews","qa","defects","pull_requests","blockers"):
        if not isinstance(s[k],list): raise ValueError("Expected list: "+k)
    for k in ("approvals","release"):
        if not isinstance(s[k],dict): raise ValueError("Expected object: "+k)
    return s

def save(s):
    STATE.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.NamedTemporaryFile(mode="w",dir=STATE.parent,delete=False,encoding="utf-8") as f:
        json.dump(s,f,indent=2); f.write("\n"); tmp=f.name
    os.replace(tmp,STATE)

def fingerprint():
    names = subprocess.check_output(["git","ls-files","-z","--cached","--others","--exclude-standard"],cwd=ROOT).split(b"\0")
    h=hashlib.sha256()
    for raw in sorted(set(names)):
        if not raw: continue
        rel=os.fsdecode(raw)
        if rel in MANAGED or rel.startswith(".sdlc/") or (rel.startswith("docs/defects/") and rel.endswith(".md")): continue
        p=ROOT / rel
        h.update(raw+b"\0")
        if p.is_symlink(): h.update(b"link:"+os.fsencode(os.readlink(p)))
        elif p.is_file(): h.update(hashlib.sha256(inside(rel).read_bytes()).digest())
        else: h.update(b"missing")
    return h.hexdigest()

def check(s,gate):
    errors=[]
    def need(cond,msg):
        if not cond: errors.append(msg)
    def doc(path,headings):
        try: content=inside(path).read_text(encoding="utf-8")
        except OSError: errors.append("Missing "+path); return ""
        for heading in headings: need(re.search(r"^## "+re.escape(heading)+r"\s*$",content,re.M) is not None, path+": missing "+heading)
        return content
    def approval(name,paths):
        a=s["approvals"].get(name,{})
        need(all(isinstance(a.get(k),str) and a[k].strip() for k in ("actor","at","response")), "Missing human approval: "+name)
        artifacts=a.get("artifacts",{})
        for p in paths:
            try: need(artifacts.get(p)==digest(p),"Missing/stale "+name+" approval: "+p)
            except OSError: errors.append("Missing approved artifact: "+p)
        need(inside("docs/approvals.md").is_file(),"Missing approval log")
    req="docs/requirements.md"; design="docs/design.md"; plan="docs/implementation-plan.md"
    need(not any(q.get("blocking") and (q.get("status")!="RESOLVED" or not str(q.get("answer","")).strip()) for q in s["questions"]),"Blocking questions unresolved")
    need(not s["blockers"],"Recorded blockers remain")
    body=doc(req,["Summary","Problem","Users and Roles","Functional Requirements","Acceptance Criteria","Out of Scope","Open Questions"])
    fr=[]; ac=[]
    for r in s["requirements"]:
        rid=r.get("id",""); fr.append(rid); criteria=r.get("acceptance_criteria",[]); ac.extend(criteria)
        need(bool(re.fullmatch(r"FR-\d{3,}",rid)) and rid in body,"Invalid/missing requirement "+rid)
        need(bool(criteria),"No acceptance criteria for "+rid)
        for a in criteria: need(bool(re.fullmatch(r"AC-\d{3,}-\d{2,}",a)) and a in body,"Invalid/missing acceptance criterion "+a)
    need(bool(fr) and len(fr)==len(set(fr)),"Requirements absent or duplicate")
    need(bool(ac) and len(ac)==len(set(ac)),"Acceptance criteria absent or duplicate")
    if gate=="requirements": return errors
    approval("requirements",[req])
    db=doc(design,["Architecture and Components","API Contracts and Interfaces","Data Model and Migrations","Security and Failure Handling","ADRs"])
    for rid in fr: need(rid in db,"Design missing "+rid)
    if gate=="design": return errors
    approval("design",[design])
    pb=doc(plan,["Tickets","Execution Order","Coverage and Risks"])
    tickets=s["tickets"]; ids=[t.get("id") for t in tickets]; covered=set(); done=set()
    need(bool(ids) and len(ids)==len(set(ids)),"Tickets absent or duplicate")
    for t in tickets:
        tid=t.get("id",""); deps=t.get("dependencies",[]); ca=t.get("acceptance_criteria",[])
        need(bool(re.fullmatch(r"T-\d{3,}",tid)) and tid in pb,"Invalid/missing ticket "+tid)
        need(bool(ca) and set(ca)<=set(ac),"Invalid ticket coverage "+tid); covered.update(ca)
        need(set(deps)<=done,"Dependency unknown, cyclic or out of order: "+tid); done.add(tid)
    need(set(ac)<=covered,"Plan misses acceptance criteria")
    if gate=="planning": return errors
    approval("planning",[plan])
    for t in tickets:
        need(bool(re.fullmatch(r"https://github\.com/"+re.escape(s["repository"])+r"/issues/\d+",t.get("issue_url",""))),"Missing or wrong-repo issue: "+str(t.get("id")))
    if gate=="tickets": return errors
    approval("implementation",[req,design,plan])
    current=next((t for t in tickets if t.get("id")==s["current_ticket"]),None)
    if gate in ("implementation","development"):
        need(current is not None,"No active ticket")
        if current:
            byid={t["id"]:t for t in tickets}
            for d in current.get("dependencies",[]): need(byid.get(d,{}).get("status")=="validated","Dependency not validated: "+d)
    if gate=="implementation": return errors
    candidate=fingerprint()
    # A newer failed run must not be hidden by an earlier passing run.
    latest={}
    for run in s["test_runs"]:
        if run.get("candidate")!=candidate or not run.get("argv"): continue
        if gate=="development" and run.get("ticket")!=s["current_ticket"]: continue
        key=(run.get("ticket"),tuple(run["argv"]))
        latest[key]=run
    test_ac=set()
    for run in latest.values():
        need(run.get("exit_code")==0,"Latest test run failed: "+str(run.get("argv")))
        if run.get("exit_code")==0: test_ac.update(run.get("acceptance_criteria",[]))
    expected=set(current.get("acceptance_criteria",[])) if gate=="development" and current else set(ac)
    need(bool(expected) and expected<=test_ac,"Missing current passing test evidence")
    if gate=="development":
        for kind in ("code","security"):
            matches=[r for r in s["reviews"] if r.get("ticket")==s["current_ticket"] and r.get("kind")==kind and r.get("candidate")==candidate]
            need(bool(matches) and matches[-1].get("status")=="PASS" and not any(f.get("severity","").lower() in {"critical","high","blocking"} and f.get("status")!="resolved" for f in matches[-1].get("findings",[])),"Missing/current blocking "+kind+" review")
        return errors
    need(all(t.get("status")=="validated" for t in tickets),"Unvalidated tickets remain")
    qa_ac=set()
    for q in s["qa"]:
        if q.get("candidate")==candidate and q.get("status")=="PASS" and q.get("environment") and q.get("evidence") and q.get("source") in {"observed","tester-reported"}: qa_ac.update(q.get("acceptance_criteria",[]))
        if q.get("candidate")==candidate: need(q.get("status")=="PASS","QA failed/blocked/not run: "+str(q.get("id")))
    need(set(ac)<=qa_ac,"Missing current QA acceptance evidence")
    need(not any(d.get("blocking") and d.get("status") not in {"VERIFIED","CLOSED"} for d in s["defects"]),"Unresolved blocking defects")
    if gate=="qa": return errors
    for t in tickets:
        prs=[p for p in s["pull_requests"] if p.get("ticket")==t["id"] and p.get("verified") is True and p.get("status")=="merged" and p.get("head_sha") and re.fullmatch(r"https://github\.com/"+re.escape(s["repository"])+r"/pull/\d+",p.get("url",""))]
        need(bool(prs),"Missing verified merged PR for "+t["id"])
    rel=s["release"]
    need(rel.get("candidate")==candidate,"Release candidate changed")
    need(rel.get("security_checked") is True and rel.get("configuration_checked") is True,"Security/configuration not checked")
    need(bool(rel.get("rollback")),"Rollback not documented")
    doc("docs/release-readiness.md",["Candidate and Environment","Acceptance Coverage","QA and Defects","Security and Configuration","Verdict"])
    return errors

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest="action",required=True)
    c=sub.add_parser("check"); c.add_argument("gate",choices=["requirements","design","planning","tickets","implementation","development","qa","release"])
    h=sub.add_parser("hash"); h.add_argument("path")
    sub.add_parser("fingerprint")
    t=sub.add_parser("run-tests"); t.add_argument("--ticket",required=True); t.add_argument("--ac",action="append",required=True); t.add_argument("argv",nargs=argparse.REMAINDER)
    args=parser.parse_args()
    try:
        if args.action=="hash": print(digest(args.path)); return 0
        if args.action=="fingerprint": print(fingerprint()); return 0
        s=load()
        if args.action=="check":
            errors=check(s,args.gate); print(json.dumps({"gate":args.gate,"passed":not errors,"errors":errors},indent=2)); return 1 if errors else 0
        argv=args.argv[1:] if args.argv[:1]==["--"] else args.argv
        if not argv: raise ValueError("Provide approved test argv after --")
        known={a for r in s["requirements"] for a in r["acceptance_criteria"]}
        if not set(args.ac)<=known: raise ValueError("Unknown acceptance criterion")
        if args.ticket!="release" and args.ticket not in {t["id"] for t in s["tickets"]}: raise ValueError("Unknown ticket")
        before=fingerprint()
        try: code=subprocess.run(argv,cwd=ROOT,timeout=300,check=False).returncode
        except subprocess.TimeoutExpired: code=124
        except OSError: code=127
        after=fingerprint()
        if after!=before: code=1; print("Source snapshot changed during test run",file=sys.stderr)
        run={"ticket":args.ticket,"argv":argv,"exit_code":code,"candidate":before,"at":datetime.now(timezone.utc).isoformat(),"acceptance_criteria":args.ac}
        s["test_runs"].append(run); save(s); print(json.dumps(run,indent=2)); return 0 if code==0 else 1
    except (ValueError,OSError,KeyError,TypeError,subprocess.CalledProcessError) as e:
        print(json.dumps({"passed":False,"error":str(e)}),file=sys.stderr); return 1

if __name__=="__main__":
    sys.exit(main())
