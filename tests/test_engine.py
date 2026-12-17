from pathlib import Path
import pytest
from app.engine import confined_root, run_allowlisted
from app.config import WORKSPACE_ROOT

def test_workspace_is_confined(tmp_path, monkeypatch):
    monkeypatch.setattr('app.engine.WORKSPACE_ROOT',tmp_path/'ws')
    assert confined_root(str(tmp_path/'ws'/'project')).exists()
    with pytest.raises(ValueError): confined_root(str(tmp_path/'outside'))

def test_command_not_allowlisted(tmp_path):
    with pytest.raises(ValueError): run_allowlisted(tmp_path,'powershell', ['-Command','echo unsafe'])

def test_allowlist_normalizes_windows_python_executable():
    from app.engine import _allowlist_name
    assert _allowlist_name(r"C:\\Python311\\python.exe") == "python"
    assert _allowlist_name("pytest.EXE") == "pytest"
    assert _allowlist_name("/usr/bin/python") == "python"

def test_run_tests_accepts_windows_python_executable(tmp_path, monkeypatch):
    from types import SimpleNamespace
    import app.engine as engine

    executable = r"C:\\Python311\\python.exe"
    monkeypatch.setattr(engine.sys, "executable", executable)
    monkeypatch.setattr(engine, "event", lambda *args, **kwargs: None)
    monkeypatch.setattr(
        engine.subprocess,
        "run",
        lambda *args, **kwargs: SimpleNamespace(returncode=0, stdout="", stderr=""),
    )

    result = engine.run_tests(tmp_path)
    assert result["returncode"] == 0
    assert result["argv"] == [executable, "-m", "pytest", "-q"]
