"""Model dosyası için sahte imza yerine içerik özeti üretir.

Gerçek promosyon cosign ile yapılır; bu fonksiyon testte ağ istemez.
"""

import hashlib
from pathlib import Path


def digest(path: Path) -> str:
    data = path.read_bytes()
    return hashlib.sha256(data).hexdigest()
