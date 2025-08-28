# cli.py
import argparse
from nlu import parse
from file_ops import create_file, edit_file, create_fastapi_project, run_fastapi
from git_ops import ensure_repo, add_and_commit
from logger_ops import log
import time
import json
import sys
from pathlib import Path

def handle_command(command: str):
    start = time.perf_counter()
    parsed = parse(command)
    intent = parsed.get("intent")
    params = parsed.get("params", {})
    source = parsed.get("source", "rules")

    if intent == "create_file":
        path = params.get("path")
        ok, msg = create_file(path)
        latency = (time.perf_counter() - start) * 1000
        row = log("create_file", msg, "success" if ok else "failure", "" if ok else msg, latency, meta={"source": source})
        print(json.dumps(row, indent=2))
        return

    if intent == "edit_file":
        path = params.get("path")
        content = params.get("content", "/* edited */")
        ok, msg = edit_file(path, content)
        latency = (time.perf_counter() - start) * 1000
        row = log("edit_file", msg, "success" if ok else "failure", "" if ok else msg, latency, meta={"source": source})
        print(json.dumps(row, indent=2))
        return

    if intent == "create_fastapi":
        name = params.get("project_name", "fastapi_app")
        ok, msg = create_fastapi_project(name)
        latency = (time.perf_counter() - start) * 1000
        row = log("create_fastapi", msg, "success" if ok else "failure", "" if ok else msg, latency, meta={"project": name, "source": source})
        print(json.dumps(row, indent=2))
        return

    if intent == "git_commit":
        msg = params.get("message", "Auto commit")
        ensure_repo(".")
        ok, gmsg = add_and_commit(msg, ".")
        latency = (time.perf_counter() - start) * 1000
        row = log("git_commit", gmsg, "success" if ok else "failure", "" if ok else gmsg, latency, meta={"source": source})
        print(json.dumps(row, indent=2))
        return

    if intent == "run_project":
        project = params.get("project")
        target = project if project else "."
        ok, msg = run_fastapi(target)
        latency = (time.perf_counter() - start) * 1000
        row = log("run_project", msg, "success" if ok else "failure", "" if ok else msg, latency, meta={"project": target})
        print(json.dumps(row, indent=2))
        return

    if intent == "show_logs":
        p = Path("logs.csv")
        if p.exists():
            print(p.read_text())
        else:
            print("No logs yet.")
        return

    latency = (time.perf_counter() - start) * 1000
    row = log("unknown", f"Could not parse: {command}", "failure", "", latency, meta={"parsed": parsed})
    print(json.dumps(row, indent=2))

def repl():
    print("AI-Native-CLI shell — type 'exit' to quit")
    while True:
        try:
            cmd = input(">>> ").strip()
            if not cmd:
                continue
            if cmd.lower() in ("exit","quit"):
                print("bye")
                return
            handle_command(cmd)
        except KeyboardInterrupt:
            print("\nInterrupted. Type 'exit' to quit.")
        except Exception as e:
            import traceback; traceback.print_exc()
            print("Error:", e)

def main():
    parser = argparse.ArgumentParser(prog="ai_native_cli", description="AI-Native CLI (Mukkti custom)")
    parser.add_argument("command", nargs="*", help="Natural language command. Use 'shell' to enter interactive mode.")
    args = parser.parse_args()
    if not args.command:
        print("No command provided. Use 'shell' to enter interactive mode.")
        return
    if len(args.command) == 1 and args.command[0].lower() == "shell":
        repl()
        return
    command_text = " ".join(args.command)
    handle_command(command_text)

if __name__ == "__main__":
    main()