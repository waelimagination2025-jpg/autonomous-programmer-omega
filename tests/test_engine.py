from pathlib import Path
import pytest
from app.engine import confined_root, run_allowlisted
from app.config import WORKSPACE_ROOT
from app.db import init_db

def test_workspace_is_confined(tmp_path, monkeypatch):
    monkeypatch.setattr('app.engine.WORKSPACE_ROOT',tmp_path/'ws')
    assert confined_root(str(tmp_path/'ws'/'project')).exists()
    with pytest.raises(ValueError): confined_root(str(tmp_path/'outside'))

def test_command_not_allowlisted(tmp_path):
    with pytest.raises(ValueError): run_allowlisted(tmp_path,'powershell', ['-Command','echo unsafe'])


def test_command_path_cannot_bypass_allowlist(tmp_path):
    for command in (
        "/usr/bin/python",
        "./python",
        "../python",
        r"C:\\Windows\\System32\\python.exe",
        r"..\\python",
    ):
        with pytest.raises(ValueError, match="not a filesystem path"):
            run_allowlisted(tmp_path, command, ["-c", "print('blocked')"])


def test_allowlisted_bare_command_still_executes(tmp_path, monkeypatch):
    monkeypatch.setattr('app.db.DATABASE_PATH', tmp_path/'data'/'test.db')
    init_db()
    result = run_allowlisted(tmp_path, "python", ["-c", "print('allowlisted')"])
    assert result["returncode"] == 0
    assert result["stdout"].strip() == "allowlisted"
