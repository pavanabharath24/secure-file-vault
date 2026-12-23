from pathlib import Path
from src.vault import build_manifest, hash_bytes, verify_manifest


def test_hash_bytes_deterministic():
    assert hash_bytes(b"pipetrust") == hash_bytes(b"pipetrust")
    assert hash_bytes(b"a") != hash_bytes(b"b")


def test_manifest_verification(tmp_path: Path):
    sample = tmp_path / "config.txt"
    sample.write_text("version=1", encoding="utf-8")
    manifest = build_manifest(tmp_path)
    assert verify_manifest(tmp_path, manifest) == []

    sample.write_text("version=2", encoding="utf-8")
    assert verify_manifest(tmp_path, manifest) == ["config.txt"]
