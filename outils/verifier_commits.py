"""Verifier les messages de commit d'une pull request."""

import argparse
import re
import subprocess

PATTERN = re.compile(
    r"(feat|fix|docs|style|refactor|test|chore|ci|build|perf)"
    r"(?:\([^\s()]+\))?!?: \S.*"
)


def valid_subject(subject):
    return PATTERN.fullmatch(subject) is not None


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("base")
    parser.add_argument("head")
    args = parser.parse_args()

    result = subprocess.run(
        [
            "git",
            "log",
            "--no-show-signature",
            "--no-notes",
            "--format=%H%x09%s",
            f"{args.base}..{args.head}",
            "--",
        ],
        check=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )

    errors = 0
    total = 0

    for line in result.stdout.splitlines():
        sha, subject = line.split("\t", 1)
        total += 1

        if valid_subject(subject):
            print(f"OK {sha[:12]} : {subject}")
        else:
            print(f"ERREUR {sha[:12]} : {subject}")
            errors += 1

    print(f"Commits verifies : {total}")
    print(f"Messages invalides : {errors}")

    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
