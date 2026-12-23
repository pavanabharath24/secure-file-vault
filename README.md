# Secure File Vault

A Python file integrity and SHA-256 manifest verifier for detecting unauthorized file modifications.

## Features
- Compute deterministic SHA-256 digests for bytes and files
- Build and verify integrity manifests
- Detect modified or missing entries

## Running Tests
```bash
pip install -r requirements.txt
pytest tests/ -v
```
