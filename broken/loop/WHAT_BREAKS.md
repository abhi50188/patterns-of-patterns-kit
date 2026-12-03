# loop: two scripts that depend on each other

**Changes:** `summary/files.py` has a small helper that imports `send.py`, and `send.py` already imports `files.py`. The helper is never called, so every level still runs.

**What breaks:** the dependencies no longer run one way. As a matrix, they can't be ordered triangular; there's a loop.

**Which check catches it:** Structure ("LOOP: files, send"). Each level may still run, which is why the other checks miss it.
