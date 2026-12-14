"""CLI for ops-repo-scorecard."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import __version__
from .core import score_repo, score_repos


def build_parser():
    p = argparse.ArgumentParser(prog="ops-repo-scorecard", description="Score repo hygiene gates.")
    p.add_argument("paths", nargs="+", type=Path)
    p.add_argument("--format", choices=["text", "json"], default="text")
    p.add_argument("--min-score", type=int, default=0, help="exit 1 below this score")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        repos = score_repos(args.paths) if len(args.paths) > 1 else [score_repo(args.paths[0])]
        if args.format == "json":
            print(json.dumps(repos, indent=2))
        else:
            for repo in repos:
                print(
                    f"{repo['name']}: {repo['score']}/100 ({repo['grade']}) "
                    f"missing={','.join(repo['missing']) or 'none'}"
                )
        return 1 if repos and min(r["score"] for r in repos) < args.min_score else 0
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
