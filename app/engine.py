from pathlib import Path
import subprocess, sys
from .config import WORKSPACE_ROOT, ALLOWED_COMMANDS
from .db import event

def confined_root(raw: str) -> Path:
    WORKSPACE_ROOT.mkdir(parents=True, exist_ok=True)
    root=Path(raw).expanduser().resolve()
    try: root.relative_to(WORKSPACE_ROOT)
    except ValueError: raise ValueError(f"Project root must be inside WORKSPACE_ROOT ({WORKSPACE_ROOT})")
    root.mkdir(parents=True, exist_ok=True)
    return root

def _allowlist_name(command: str) -> str:
    """Return a platform-neutral executable basename for allowlist checks."""
    name=command.replace("\\", "/").rsplit("/",1)[-1].lower()
    return name[:-4] if name.endswith(".exe") else name

def run_allowlisted(root: Path, command: str, args: list[str], timeout: int=120):
    # sys.executable is commonly named python.exe on Windows.
    name=_allowlist_name(command)
    if name not in ALLOWED_COMMANDS: raise ValueError(f"Command not allowlisted: {name}")
    if any('\x00' in a for a in args): raise ValueError("NUL byte in argument")
    # Use argument arrays, never shell=True. This is not a hostile-code sandbox.
    argv=[command,*args]
    result=subprocess.run(argv,cwd=root,capture_output=True,text=True,timeout=timeout,shell=False)
    event("INFO","command_executed",{"cwd":str(root),"argv":argv,"returncode":result.returncode})
    return {"argv":argv,"returncode":result.returncode,"stdout":result.stdout[-12000:],"stderr":result.stderr[-12000:]}

def run_tests(root: Path):
    py=sys.executable
    return run_allowlisted(root,py,["-m","pytest","-q"],timeout=300)
