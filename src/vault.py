import hashlib
from pathlib import Path
from typing import Dict, List


def hash_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def hash_file(path: Path) -> str:
    return hash_bytes(path.read_bytes())


def build_manifest(directory: Path) -> Dict[str, str]:
    manifest: Dict[str, str] = {}
    for file_path in sorted(directory.rglob("*")):
        if file_path.is_file():
            rel = file_path.relative_to(directory).as_posix()
            manifest[rel] = hash_file(file_path)
    return manifest


def verify_manifest(directory: Path, expected: Dict[str, str]) -> List[str]:
    mismatches: List[str] = []
    for rel, expected_digest in expected.items():
        target = directory / rel
        if not target.exists() or hash_file(target) != expected_digest:
            mismatches.append(rel)
    return mismatches
