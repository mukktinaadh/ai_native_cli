# nlu.py
import re
from typing import Dict, Any

def rule_parse(text: str) -> Dict[str, Any]:
    t = text.strip()
    lower = t.lower()

    # create fastapi: "create a fastapi project named myapp" / "create fastapi myapp"
    if "create" in lower and ("fastapi" in lower or "fast api" in lower):
        name = extract_name(t, default="fastapi_app")
        return {"intent": "create_fastapi", "params": {"project_name": name}, "source": "rules"}

    # create file: "create file examples/hello.txt"
    m = re.search(r'create (?:a )?file\s+([^\s]+)', t, flags=re.I)
    if m:
        return {"intent": "create_file", "params": {"path": m.group(1)}, "source": "rules"}

    # edit / append: "edit file examples/hello.txt add Hello"
    m2 = re.search(r'(?:edit|append|add to) (?:file )?([^\s]+)\s*(?:add|with)?\s*(.*)', t, flags=re.I)
    if m2:
        path = m2.group(1)
        content = m2.group(2).strip() or "/* edited by AI-Native-CLI */"
        return {"intent": "edit_file", "params": {"path": path, "content": content}, "source": "rules"}

    # git commit: "commit with message Initial commit"
    if "commit" in lower:
        m3 = re.search(r'commit (?:with message)?\s*[:\-"]?\s*(.*)', t, flags=re.I)
        msg = m3.group(1).strip() if m3 and m3.group(1).strip() else "Auto commit from AI-Native-CLI"
        return {"intent": "git_commit", "params": {"message": msg}, "source": "rules"}

    # run project: "run fastapi" or "run project"
    if "run" in lower and ("fastapi" in lower or "project" in lower):
        # optional: parse project name "run fastapi myapp"
        m4 = re.search(r'run (?:fastapi )?([^\s]+)', t, flags=re.I)
        if m4:
            return {"intent": "run_project", "params": {"project": m4.group(1)}, "source": "rules"}
        return {"intent": "run_project", "params": {}, "source": "rules"}

    # show logs
    if "show logs" in lower or "view logs" in lower or "showlog" in lower:
        return {"intent": "show_logs", "params": {}, "source": "rules"}

    return {"intent": "unknown", "params": {"text": t}, "source": "rules"}

def extract_name(text: str, default: str):
    m = re.search(r'named\s+([^\s,]+)', text, flags=re.I)
    if m:
        return m.group(1)
    tokens = text.strip().split()
    if tokens:
        last = tokens[-1]
        if "." in last or last.isidentifier():
            return last
    return default

def parse(text: str) -> Dict[str, Any]:
    """
    Rule-first deterministic parser. Returns dict:
    { "intent": "...", "params": {...}, "source": "rules" }
    """
    return rule_parse(text)