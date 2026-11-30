
"""Verifier les messages de commit d'une pull request."""

import argparse
import re
import subprocess

PATTERN = re.compile(
    r"(feat|fix|docs|style|refactor|test|chore|ci|build|perf)"
    r"(?:\([^\s()]+\))?!?: \S.*"
)

MERGE_PATTERN = re.compile(
    r"Merge pull request #[1-9][0-9]* from [^/\s]+/\S+"
)


def valid_subject(subject, parents=()):
    """Valider un message conventionnel ou une fusion GitHub reelle."""
    if PATTERN.fullmatch(subject):
        return True

    return len(parents) == 2 and MERGE_PATTERN.fullmatch(subject) is not None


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
            "--format=%H%x09%P%x09%s",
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
        sha, parents, subject = line.split("\t", 2)
        total += 1

        if valid_subject(subject, parents.split()):
            print(f"OK {sha[:12]} : {subject}")
        else:
            print(f"ERREUR {sha[:12]} : {subject}")
            errors += 1

    print(f"Commits verifies : {total}")
    print(f"Messages invalides : {errors}")

    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
