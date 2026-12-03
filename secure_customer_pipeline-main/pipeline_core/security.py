import hashlib
from pathlib import Path


def safe_output_path(filename, base_out):

    base = Path(base_out).resolve()
    candidate = (base / filename).resolve()

    if not candidate.is_relative_to(base) or candidate == base:
        raise ValueError("Path Traversal Blocked")

    return candidate


def sha256_file(file_path, chunk_size=4096):

    digest = hashlib.sha256()

    with open(file_path, "rb") as file:

        for chunk in iter(lambda: file.read(chunk_size), b""):
            digest.update(chunk)

    return digest.hexdigest()