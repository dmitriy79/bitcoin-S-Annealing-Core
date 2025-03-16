from typing import Any, Optional
import json
from pathlib import Path

class Config:
    def __init__(self, config_file: str = 'config.json'):
        self.config_file = Path(config_file)
        if not self.config_file.exists():
            raise FileNotFoundError(f"Config file not found: {config_file}")
            
        with open(self.config_file, 'r') as f:
            self.config = json.load(f)
            
        self.validate_config()
    
    def validate_config(self) -> None:
        required_fields = [
            'starting_key',
            'max_iterations',
            'initial_temperature'
        ]
        missing = [field for field in required_fields if field not in self.config]
        if missing:
            raise ValueError(f"Missing required config fields: {missing}")

    def get(self, key, default=None):
        return self.config.get(key, default)
