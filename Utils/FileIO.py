import json
from datetime import datetime
from typing import Optional, Tuple

def checkpoint_save(key: int, energy: float, iteration: int, filename: str = 'checkpoint.txt') -> None:
    """Save checkpoint data in JSON format"""
    checkpoint_data = {
        "key": key,
        "energy": energy,
        "iteration": iteration,
        "timestamp": datetime.now().isoformat()
    }
    
    try:
        # Backup existing checkpoint
        with open(filename, 'r') as f:
            old_data = f.read()
            with open(filename + '.backup', 'w') as backup:
                backup.write(old_data)
    except FileNotFoundError:
        pass
    
    # Write new checkpoint
    with open(filename, 'w') as f:
        json.dump(checkpoint_data, f, indent=2)

def load_checkpoint(filename: str = 'checkpoint.txt') -> Optional[Tuple[int, float, int]]:
    """Load checkpoint data from JSON format"""
    try:
        with open(filename, 'r') as f:
            data = json.load(f)
            return (data["key"], data["energy"], data["iteration"])
    except FileNotFoundError:
        return None
    except json.JSONDecodeError:
        # Try to load backup if main file is corrupted
        try:
            with open(filename + '.backup', 'r') as f:
                data = json.load(f)
                return (data["key"], data["energy"], data["iteration"])
        except (FileNotFoundError, json.JSONDecodeError):
            return None
