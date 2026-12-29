"""Commit & auto-push the dashboard + monthly data files to GitHub.

Usage:
    python push.py                 # auto message with current date
    python push.py "update 2027-01" # custom commit message
"""
import subprocess, sys, datetime, os

ROOT = os.path.dirname(os.path.abspath(__file__))
FILES = ["dashboard.html", "data/index.js"] + [
    f"data/{f}" for f in sorted(os.listdir(os.path.join(ROOT, "data")))
    if (f.endswith(".js") or f.endswith(".json")) and f != "index.js"
]

def run(*args):
    r = subprocess.run(["git", "-C", ROOT, *args], capture_output=True, text=True)
    return r.returncode, (r.stdout + r.stderr).strip()

def main():
    msg = " ".join(sys.argv[1:]) or ("update dashboard " + datetime.date.today().isoformat())
    run("add", "--", *FILES)
    rc, out = run("status", "--porcelain", "--", *FILES)
    if not out:
        print("No changes to push.")
        return
    rc, out = run("commit", "-m", msg)
    print(out)
    rc, out = run("push", "origin", "main")
    print(out)
    if rc != 0:
        sys.exit(rc)

if __name__ == "__main__":
    main()
