"""Package the project as a clean ZIP (no secrets, caches or virtualenvs).

Usage:  python make_zip.py [output.zip]
"""
import os, sys, zipfile
ROOT = os.path.dirname(os.path.abspath(__file__))
SKIP_DIRS = {".venv", "venv", "__pycache__", ".git", ".pytest_cache", "node_modules", ".idea", ".vscode"}
SKIP_FILES = {".env", ".DS_Store"}
SKIP_EXT = (".pyc", ".zip", ".log")

def main(out=None):
    name = os.path.basename(ROOT)
    out = out or os.path.join(os.path.dirname(ROOT), f"{name}.zip")
    n = 0
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for d, dirs, files in os.walk(ROOT):
            dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
            for f in files:
                if f in SKIP_FILES or f.endswith(SKIP_EXT) or (f.startswith(".env") and f != ".env.example"):
                    continue
                p = os.path.join(d, f)
                z.write(p, os.path.join(name, os.path.relpath(p, ROOT))); n += 1
    print(f"Wrote {out} ({n} files)")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
