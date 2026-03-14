"""
Image metadata manager.

Stores relationships between:
- images
- detected areas
- thermal anomalies
"""

from tools.utils import FileUtils


class ImageMetadataStore:

    def __init__(self):

        self.data = []

    def add(self, record):

        self.data.append(record)

    def save(self, path):

        FileUtils.save_json(self.data, path)

    def load(self, path):

        return FileUtils.load_json(path)