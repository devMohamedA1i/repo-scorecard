from ops_repo_scorecard import score_repo
from ops_repo_scorecard.cli import main


def make_repo(root, full=True):
    root.mkdir(parents=True, exist_ok=True)
    (root / "README.md").write_text("# x\n")
    if full:
        (root / "LICENSE").write_text("Apache-2.0\n")
        workflows = root / ".github" / "workflows"
        workflows.mkdir(parents=True)
        (workflows / "ci.yml").write_text("name: CI\n")
        (root / "tests").mkdir()
        (root / "Dockerfile").write_text("FROM scratch\n")
        (root / ".gitignore").write_text(".venv/\n")
        (root / "pyproject.toml").write_text("[project]\nname='x'\n")
    return root


def test_full_score(tmp_path):
    result = score_repo(make_repo(tmp_path / "good"))
    assert result["score"] == 100
    assert result["grade"] == "A"
    assert result["missing"] == []


def test_partial_score(tmp_path):
    result = score_repo(make_repo(tmp_path / "bare", full=False))
    assert result["score"] == 15
    assert "ci_workflow" in result["missing"]


def test_cli(tmp_path, capsys):
    repo = make_repo(tmp_path / "good")
    assert main([str(repo), "--format", "json", "--min-score", "90"]) == 0
    assert '"score": 100' in capsys.readouterr().out
