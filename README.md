# ops-repo-scorecard

Scores local git repos against engineering hygiene gates (CI, tests, license, Docker, README).
Written in Python for DevOps, observability, and release operations, it runs locally and its test suite is fully testable offline.

## Problem

Portfolio hygiene drifts repo by repo. This scorecard grades each repo out of 100 across seven gates so gaps are visible at a glance.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. Score one repo:

```bash
ops-repo-scorecard ./my-service
```

3. Score a studio tree and gate CI:

```bash
ops-repo-scorecard Repos --format json --min-score 80
```

## Architecture

Gates award points for README (15), LICENSE (15), CI workflow (20), tests (20), Dockerfile (10), `.gitignore` (10), and a build manifest (10). Passing a `Repos` root expands `Day*/*` children. Scores map to A–F grades; `--min-score` fails CI below a threshold.

## Usage

```python
from ops_repo_scorecard import score_repo

print(score_repo("./my-service")["missing"])
```

CLI flags: positional `paths`, `--format {text,json}`, and `--min-score N`.

## License

Apache-2.0. See [LICENSE](LICENSE).
