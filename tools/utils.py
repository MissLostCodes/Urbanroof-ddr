"""
Utility helpers shared across the project.
Avoids repeating logic across modules.
"""

import os
import json

class FileUtils:

    @staticmethod
    def ensure_dir(path: str):
        """Create directory if not exists"""
        if not os.path.exists(path):
            os.makedirs(path)

    @staticmethod
    def save_json(data, path):
        """Save dictionary as JSON"""
        with open(path, "w") as f:
            json.dump(data, f, indent=2)

    @staticmethod
    def load_json(path):
        """Load JSON file"""
        with open(path) as f:
            return json.load(f)