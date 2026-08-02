import pytest
from pathlib import Path
from dev_agent_toolkit import tree
from dev_agent_toolkit import diff
from unittest.mock import patch, MagicMock

def test_get_ignore_spec(tmp_path):
    (tmp_path / ".gitignore").write_text("secret.txt\n")
    spec = tree.get_ignore_spec(tmp_path)
    assert spec.match_file("secret.txt")
    assert spec.match_file("node_modules/index.js")
    assert not spec.match_file("main.py")

def test_generate_tree(tmp_path):
    (tmp_path / "src").mkdir()
    (tmp_path / "src" / "main.py").write_text("")
    (tmp_path / "node_modules").mkdir()
    (tmp_path / "node_modules" / "test.js").write_text("")
    
    output = tree.generate_tree(str(tmp_path))
    assert "src/" in output
    assert "main.py" in output
    assert "node_modules" not in output

def test_get_git_diff():
    with patch('dev_agent_toolkit.diff.subprocess.run') as mock_run:
        mock_result = MagicMock()
        mock_result.stdout = "diff output"
        mock_run.return_value = mock_result
        
        assert diff.get_git_diff() == "diff output"
        mock_run.assert_called_once_with(["git", "diff", "--unified=1"], capture_output=True, text=True, check=True)
