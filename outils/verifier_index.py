#!/usr/bin/env python3
"""Vérifie l'index Git avant commit (fichiers sensibles, secrets évidents et taille)."""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

MAX_FILE_BYTES = 5 * 1024 * 1024  # 5 Mo

FORBIDDEN_NAMES = {
    ".env",
    ".env.local",
    ".env.production",
    "id_rsa",
    "id_ed25519",
    "id_ecdsa",
    "id_dsa",
}

FORBIDDEN_SUFFIXES = (".pem", ".key", ".p12", ".pfx", ".jks", ".keystore")

SECRET_PATTERNS = [
    re.compile(r"-----BEGIN[ A-Z0-9_-]*PRIVATE KEY-----"),
    re.compile(r"\bghp_[A-Za-z0-9]{20,}\b"),
    re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}\b"),
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
]


def get_staged_paths() -> list[str]:
    res = subprocess.run(
        ["git", "diff", "--cached", "--name-only", "--diff-filter=ACMR"],
        capture_output=True,
        text=True,
        check=True,
    )
    return [line.strip() for line in res.stdout.splitlines() if line.strip()]


def main() -> int:
    paths = get_staged_paths()
    errors: list[str] = []

    for rel in paths:
        path = Path(rel)
        name = path.name

        if name in FORBIDDEN_NAMES or name.startswith(".env."):
            errors.append(f"Fichier sensible interdit dans l'index : {rel}")
            continue

        if name.lower().endswith(FORBIDDEN_SUFFIXES):
            errors.append(f"Clé ou certificat interdit dans l'index : {rel}")
            continue

        if path.exists() and path.is_file():
            size = path.stat().st_size
            if size > MAX_FILE_BYTES:
                errors.append(f"Fichier trop volumineux (> 5 Mo, {size} octets) : {rel}")

            staged_blob = subprocess.run(
                ["git", "show", f":{rel}"],
                capture_output=True,
            )
            if staged_blob.returncode == 0:
                text = staged_blob.stdout.decode("utf-8", errors="ignore")
                for pattern in SECRET_PATTERNS:
                    if pattern.search(text):
                        errors.append(f"Motif de secret détecté dans l'index ({rel})")
                        break

    if errors:
        for err in errors:
            print(f"[ERREUR verifier_index] {err}", file=sys.stderr)
        return 1

    print("[OK verifier_index] Index validé.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
