import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

SCRIPT=pathlib.Path(__file__).resolve().parents[1]/"validation/check.py"
TEMPLATE=SCRIPT.parents[1]/"templates/state.json"
class ValidationTests(unittest.TestCase):
    def test_missing_state_blocks(self):
        with tempfile.TemporaryDirectory() as d:
            r=subprocess.run([sys.executable,str(SCRIPT),"check","requirements"],cwd=d,capture_output=True)
            self.assertNotEqual(r.returncode,0)
    def test_unresolved_question_blocks(self):
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d); (p/".sdlc").mkdir(); (p/"docs").mkdir()
            state=json.loads(TEMPLATE.read_text()); state.update(toolkit_revision="test",repository="owner/repo",questions=[{"id":"Q-001","blocking":True,"status":"OPEN"}])
            (p/".sdlc/state.json").write_text(json.dumps(state))
            r=subprocess.run([sys.executable,str(SCRIPT),"check","requirements"],cwd=d,capture_output=True,text=True)
            self.assertNotEqual(r.returncode,0)
            self.assertIn("Blocking questions unresolved",r.stdout)
    def test_outside_hash_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            r=subprocess.run([sys.executable,str(SCRIPT),"hash","../secret"],cwd=d,capture_output=True)
            self.assertNotEqual(r.returncode,0)
    def test_requirements_valid_then_blocked(self):
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d); (p/".sdlc").mkdir(); (p/"docs").mkdir()
            state=json.loads(TEMPLATE.read_text()); state.update(toolkit_revision="test",repository="owner/repo",requirements=[{"id":"FR-001","acceptance_criteria":["AC-001-01"]}])
            f=p/".sdlc/state.json"; f.write_text(json.dumps(state))
            (p/"docs/requirements.md").write_text("# Requirements\n## Summary\n## Problem\n## Users and Roles\n## Functional Requirements\nFR-001\n## Acceptance Criteria\nAC-001-01\n## Out of Scope\n## Open Questions\n")
            r=subprocess.run([sys.executable,str(SCRIPT),"check","requirements"],cwd=d,capture_output=True,text=True)
            self.assertEqual(r.returncode,0,r.stdout+r.stderr)
            state["questions"]=[{"id":"Q-001","blocking":True,"status":"OPEN"}]; f.write_text(json.dumps(state))
            r=subprocess.run([sys.executable,str(SCRIPT),"check","requirements"],cwd=d,capture_output=True,text=True)
            self.assertNotEqual(r.returncode,0)
    def test_candidate_tracks_source_not_workflow_markdown(self):
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d)
            subprocess.run(["git","init","-q"],cwd=d,check=True)
            def fingerprint():
                return subprocess.check_output([sys.executable,str(SCRIPT),"fingerprint"],cwd=d,text=True).strip()
            (p/"app.py").write_text("print(1)\n")
            (p/".gitignore").write_text("__pycache__/\n/test.db\n")
            initial=fingerprint()
            (p/"docs/defects").mkdir(parents=True)
            (p/"docs/defects/DEF-001.md").write_text("Defect evidence")
            (p/"docs/release-notes.md").write_text("Draft release notes")
            (p/"CHANGELOG.md").write_text("Changelog")
            (p/"__pycache__").mkdir()
            (p/"__pycache__/app.pyc").write_bytes(b"cache")
            (p/"test.db").write_bytes(b"temporary")
            self.assertEqual(fingerprint(),initial)
            (p/"docs/defects/fixture.json").write_text("{}")
            self.assertNotEqual(fingerprint(),initial)
            (p/"docs/defects/fixture.json").unlink()
            (p/"app.py").write_text("print(2)\n")
            self.assertNotEqual(fingerprint(),initial)

    def test_run_tests_still_rejects_candidate_changes(self):
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d)
            subprocess.run(["git","init","-q"],cwd=d,check=True)
            (p/".sdlc").mkdir()
            state=json.loads(TEMPLATE.read_text())
            state.update(toolkit_revision="test",repository="owner/repo",requirements=[{"id":"FR-001","acceptance_criteria":["AC-001-01"]}])
            (p/".sdlc/state.json").write_text(json.dumps(state))
            (p/".gitignore").write_text("/test.db\n")
            base=[sys.executable,str(SCRIPT),"run-tests","--ticket","release","--ac","AC-001-01","--",sys.executable,"-c"]
            good=subprocess.run(base+["from pathlib import Path; Path('test.db').touch()"],cwd=d,capture_output=True,text=True)
            self.assertEqual(good.returncode,0,good.stdout+good.stderr)
            bad=subprocess.run(base+["from pathlib import Path; Path('app.py').write_text('changed')"],cwd=d,capture_output=True,text=True)
            self.assertNotEqual(bad.returncode,0)
            self.assertIn("Source snapshot changed",bad.stderr)
            records=json.loads((p/".sdlc/state.json").read_text())["test_runs"]
            self.assertEqual([r["exit_code"] for r in records],[0,1])

if __name__=="__main__": unittest.main()
