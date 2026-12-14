"""Engineering-hygiene scoring for local git repositories."""

from __future__ import annotations

from pathlib import Path

GATES = [
    ("readme", 15, lambda r: (r / "README.md").exists(), "README.md"),
    (
        "license",
        15,
        lambda r: any((r / n).exists() for n in ("LICENSE", "LICENSE.md", "LICENCE")),
        "LICENSE file",
    ),
    (
        "ci_workflow",
        20,
        lambda r: (
            (r / ".github" / "workflows").exists()
            and any((r / ".github" / "workflows").glob("*.yml"))
        ),
        ".github/workflows CI",
    ),
    (
        "tests",
        20,
        lambda r: (
            (r / "tests").exists()
            or (r / "test").exists()
            or any(r.glob("test_*.py"))
            or any(r.glob("*_test.go"))
            or (r / "jest.config.js").exists()
        ),
        "test suite (tests/ dir or test files)",
    ),
    ("dockerfile", 10, lambda r: (r / "Dockerfile").exists(), "Dockerfile"),
    ("gitignore", 10, lambda r: (r / ".gitignore").exists(), ".gitignore"),
    (
        "manifest",
        10,
        lambda r: any(
            (r / n).exists()
            for n in ("pyproject.toml", "package.json", "Cargo.toml", "go.mod", "pom.xml")
        ),
        "build manifest (pyproject/package.json/...)",
    ),
]


def score_repo(root):
    base = Path(root)
    results = []
    total = 0
    for key, points, check, label in GATES:
        passed = bool(check(base))
        earned = points if passed else 0
        total += earned
        results.append(
            {"gate": key, "label": label, "points": points, "earned": earned, "passed": passed}
        )
    missing = [r["gate"] for r in results if not r["passed"]]
    grade = (
        "A"
        if total >= 90
        else "B"
        if total >= 75
        else "C"
        if total >= 60
        else "D"
        if total >= 40
        else "F"
    )
    return {
        "path": str(base),
        "name": base.name,
        "score": total,
        "grade": grade,
        "gates": results,
        "missing": missing,
    }


def score_repos(paths):
    repos = []
    for raw in paths or []:
        base = Path(raw)
        if base.is_dir() and (base / "Repos").exists():
            repos.extend(
                score_repo(child) for child in sorted(base.glob("Day*/*")) if child.is_dir()
            )
        elif base.is_dir():
            repos.append(score_repo(base))
    repos.sort(key=lambda r: (-r["score"], r["name"]))
    return repos
