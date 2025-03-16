from typing import Union
import ecdsa
import hashlib
import base58
from Utils.Hashing import hash160
import logging
from functools import lru_cache

def energy_function(key):
    """
    Calculate total energy for a given key.
    Lower energy means better match to target address.
    """
    # Arama aralığı kontrolü
    min_key = 0x80000000000000000
    max_key = 0x100000000000000000
    
    if not (min_key <= key <= max_key):
        return float('inf')
    
    try:
        prefix_energy = calculate_prefix_energy(key)
        suffix_energy = calculate_suffix_energy(key)
        
        # Ağırlıklı ortalama - prefix daha önemli
        total_energy = 0.7 * prefix_energy + 0.3 * suffix_energy
        
        # Debug log ekleyelim
        if total_energy < 50:  # Önemli bir sonuç bulunduğunda
            logging.debug(f"Low energy found: {total_energy} for key: {hex(key)}")
        
        return total_energy
    except Exception as e:
        logging.error(f"Error calculating energy for key {hex(key)}: {str(e)}")
        return float('inf')

@lru_cache(maxsize=10000)
def calculate_prefix_energy(key):
    """Calculate energy based on target hash match"""
    target_hash = bytes.fromhex('e0b8a2baee1b77fc703455f39d51477451fc8cfc')
    public_key = generate_public_key(key)
    key_hash = hash160(public_key)
    
    # Normalize hamming distance to [0, 1] range
    max_distance = len(target_hash) * 8
    normalized_distance = hamming_distance(key_hash, target_hash) / max_distance
    return normalized_distance * 100

@lru_cache(maxsize=10000)
def calculate_suffix_energy(key):
    """Calculate energy based on address match"""
    address = generate_address(key)
    target_address = "1MVDYgVaSN6iKKEsbzRUAYFrYJadLYZvvZ"
    
    if len(address) != len(target_address):
        return float('inf')
    
    if address[0] != '1':
        return float('inf')
    
    return address_similarity_score(address, target_address)

def generate_public_key(private_key: int) -> bytes:
    """Generate compressed public key from private key"""
    try:
        signing_key = ecdsa.SigningKey.from_secret_exponent(
            private_key, 
            curve=ecdsa.SECP256k1,
            hashfunc=hashlib.sha256
        )
        verifying_key = signing_key.get_verifying_key()
        return verifying_key.to_string("compressed")
    except (ValueError, TypeError) as e:
        # Handle invalid private keys
        return b'\x00' * 33  # Return invalid public key

def generate_address(private_key: int) -> str:
    """Generate Bitcoin address from private key"""
    try:
        public_key = generate_public_key(private_key)
        key_hash = hash160(public_key)
        
        # Add version byte (0x00 for mainnet)
        version_key_hash = b'\x00' + key_hash
        
        # Add checksum
        double_sha256 = hashlib.sha256(hashlib.sha256(version_key_hash).digest()).digest()
        checksum = double_sha256[:4]
        
        # Combine and encode to base58
        binary_address = version_key_hash + checksum
        address = base58.b58encode(binary_address).decode('ascii')
        return address
    except Exception as e:
        return "1" + "X" * 33  # Return invalid address

def hamming_distance(bytes1: bytes, bytes2: bytes) -> int:
    """Calculate Hamming distance between two byte sequences"""
    if len(bytes1) != len(bytes2):
        return float('inf')
    
    distance = 0
    for b1, b2 in zip(bytes1, bytes2):
        xor = b1 ^ b2
        distance += bin(xor).count('1')
    return distance

def address_similarity_score(addr1: str, addr2: str) -> float:
    """Calculate similarity score between two Bitcoin addresses"""
    if len(addr1) != len(addr2):
        return float('inf')
    
    return sum(1 for a, b in zip(addr1, addr2) if a != b)
