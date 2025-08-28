# file_ops.py
from pathlib import Path
from typing import Tuple
import subprocess
import sys

def create_file(path: str, content: str = "") -> Tuple[bool, str]:
    p = Path(path)
    if p.exists():
        return False, f"File already exists: {path}"
    if not p.parent.exists():
        p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content or "")
    return True, f"Created {path}"

def edit_file(path: str, content: str = "", mode: str = "append") -> Tuple[bool, str]:
    p = Path(path)
    if not p.exists():
        if not p.parent.exists():
            p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("")
    if mode == "append":
        with p.open("a") as f:
            f.write("\n" + content + "\n")
    else:
        p.write_text(content)
    return True, f"Edited {path}"

def create_fastapi_project(project_name: str = "fastapi_app") -> Tuple[bool, str]:
    base = Path(project_name)
    if base.exists():
        return False, f"Project folder exists: {project_name}"
    base.mkdir(parents=True, exist_ok=True)
    main = f'''from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return {{ "message": "Hello from {project_name}" }}
'''
    (base / "main.py").write_text(main)
    (base / "requirements.txt").write_text("fastapi\nuvicorn\n")
    (base / "README.md").write_text(f"# {project_name}\\nScaffold by AI-Native-CLI")
    return True, f"Created FastAPI scaffold at ./{project_name}"

def run_fastapi(project_path: str = ".") -> Tuple[bool, str]:
    p = Path(project_path)
    # if main.py in root
    if (p / "main.py").exists():
        module = "main:app"
        cwd = str(p)
    else:
        # search immediate subfolders for main.py and use module like "<folder>.main:app"
        module = None
        cwd = str(p)
        for child in p.iterdir():
            if child.is_dir() and (child / "main.py").exists():
                module = f"{child.name}.main:app"
                break
        if module is None:
            return False, "No main.py found to run a FastAPI app"
    cmd = [sys.executable, "-m", "uvicorn", module, "--reload", "--port", "8000"]
    try:
        proc = subprocess.Popen(cmd, cwd=cwd)
        return True, f"Started uvicorn (PID {proc.pid}) serving {module} (cwd={cwd})"
    except Exception as e:
        return False, f"Failed to start uvicorn: {e}"