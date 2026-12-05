"""Read-only allowlisted catalog. No arbitrary client-supplied paths."""
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parent
NAME = re.compile(r"[a-z][a-z0-9-]*\Z")
VERSION = "2.0.0-workshop.2"

def _read(path):
    if not path.is_file() or not path.resolve().is_relative_to(ROOT):
        raise ValueError("Unknown catalog entry")
    return path.read_text(encoding="utf-8")

def _name(name):
    if not NAME.fullmatch(name):
        raise ValueError("Invalid catalog name")
    return name

def _meta(content):
    lines = content.splitlines()
    if not lines or lines[0] != "---":
        raise ValueError("Missing frontmatter")
    end = lines.index("---", 1)
    values = dict(line.split(": ", 1) for line in lines[1:end])
    return {"name": values["name"], "description": values["description"]}

def get_skill(name):
    return _read(ROOT / "skills" / _name(name) / "SKILL.md")

def list_skills():
    return [_meta(_read(p)) for p in sorted((ROOT / "skills").glob("*/SKILL.md"))]

def get_agent(name):
    return _read(ROOT / "agents" / (_name(name) + ".md"))

def list_agents():
    return [_meta(_read(p)) for p in sorted((ROOT / "agents").glob("*.md"))]

def get_loop(name):
    return json.loads(_read(ROOT / "loops" / (_name(name) + ".yaml")))

def list_loops():
    return [get_loop(p.stem) for p in sorted((ROOT / "loops").glob("*.yaml"))]

def get_template(name):
    suffix = ".json" if name == "state" else ".md"
    return _read(ROOT / "templates" / (_name(name) + suffix))

def get_standard(name):
    return _read(ROOT / "standards" / (_name(name) + ".md"))

def get_model_policy():
    return json.loads(_read(ROOT / "config/model-policy.yaml"))

def get_local_validator():
    return _read(ROOT / "validation/check.py")

def get_workflow_contract():
    return _read(ROOT / "docs/workflow-contract.md")
