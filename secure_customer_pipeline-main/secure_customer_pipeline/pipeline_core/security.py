import hashlib
from pathlib import Path


def safe_output_path(filename, base_out):
    """Return a path directly inside base_out; reject traversal attempts."""
    base = Path(base_out).resolve()
    candidate = (base / filename).resolve()

    # Require the candidate to remain within the allowed output directory.
    if not candidate.is_relative_to(base) or candidate == base:
        raise ValueError("Path Traversal Blocked")

    return candidate


def sha256_file(file_path, chunk_size=4096):
    """Calculate a file's SHA-256 digest without loading it all into memory."""
    digest = hashlib.sha256()
    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(chunk_size), b""):
            digest.update(chunk)
    return digest.hexdigest()
