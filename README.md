# AI-Native-CLI - Minimal deterministic prototype

## Setup (Mac)
1. Activate venv:
   source venv/bin/activate

2. Install dependencies:
   pip install -r requirements.txt

## Usage
- Start REPL:
   python cli.py shell

- Or single-shot (no heavy quoting needed):
   python cli.py create a fastapi project named myapp
   python cli.py create file examples/hello.txt
   python cli.py edit file examples/hello.txt add Hello from Mukkti
   python cli.py commit with message Initial scaffold
   python cli.py show logs

## Files created
- logs.csv (structured logs)
- .latest.json (last command result)
- [project folders] when you run create_fastapi

## Notes
- Parser is rule-based. Deterministic: no external LLM required.