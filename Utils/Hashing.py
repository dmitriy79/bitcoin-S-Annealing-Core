import hashlib
from typing import Union
from functools import lru_cache

def sha256(data):
    return hashlib.sha256(data).digest()

def ripemd160(data):
    h = hashlib.new('ripemd160')
    h.update(data)
    return h.digest()

@lru_cache(maxsize=1024)
def hash160(public_key: Union[bytes, str]) -> bytes:
    """
    Önbellekleme ile optimize edilmiş hash160 fonksiyonu
    """
    if isinstance(public_key, str):
        public_key = bytes.fromhex(public_key)
    return ripemd160(sha256(public_key))
