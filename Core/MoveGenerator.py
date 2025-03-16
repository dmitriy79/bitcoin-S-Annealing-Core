import random

def make_large_move(key):
    # Modify multiple bits in the key
    return key ^ (1 << random.randint(0, 255))  # Example of flipping a bit

def make_small_move(key):
    # Modify a single bit or make a small change
    return key ^ (1 << random.randint(0, 255))  # Example of flipping a bit

def adaptive_move(current_key: int, temperature: float) -> int:
    """
    Generate a new key within the valid range.
    As temperature decreases, moves become smaller.
    """
    min_key = 0x80000000000000000
    max_key = 0x100000000000000000
    range_size = max_key - min_key
    
    # Temperature based step size
    # Yüksek sıcaklıkta büyük adımlar, düşük sıcaklıkta küçük adımlar
    max_step = int(range_size * (temperature / 100.0))
    min_step = int(range_size * 0.0001)  # Minimum adım boyutu
    step_size = max(min_step, min(max_step, range_size // 1000))
    
    # Random step
    step = random.randint(-step_size, step_size)
    new_key = current_key + step
    
    # Aralık içinde tut
    if new_key < min_key:
        new_key = min_key + (min_key - new_key) % (range_size)
    elif new_key > max_key:
        new_key = max_key - (new_key - max_key) % (range_size)
    
    return new_key

def high_energy_threshold():
    return 1000  # Örnek olarak bir eşik değeri
