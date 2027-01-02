from unittest.mock import MagicMock

import pytest

import tools

@pytest.fixture
def project(tmp_path, monkeypatch):
    monkeypatch.setattr(tools, "ROOT", tmp_path.resolve())
    monkeypatch.setattr(tools, "confirm", lambda question: False)
    return tmp_path

def test_outside_path_is_blocked(project):
    with pytest.raises(ValueError):
        tools.read_file("../secret.txt")

def test_declined_write(project):
    tools.write_file("a.txt", "hi")
    assert not (project / "a.txt").exists()

def test_declined_command(project, monkeypatch):
    run = MagicMock()
    monkeypatch.setattr(tools.subprocess, "run", run)
    tools.run_shell("echo hi")
    run.assert_not_called()

def test_ambiguous_edit(project, monkeypatch):
    monkeypatch.setattr(tools, "confirm", lambda question: True)
    (project / "a.txt").write_text("x x", encoding="utf-8")
    assert "found 2" in tools.edit_file("a.txt", "x", "y")
    assert (project / "a.txt").read_text(encoding="utf-8") == "x x"