import os
from typing import List
from file_filter import FileFilter


class FileFinder:
    def __init__(self, directory: str):
        self._directory = directory
        self._filters: List[FileFilter] = []
    
    def add_filter(self, file_filter: FileFilter):
        """Add a filter to the search"""
        self._filters.append(file_filter)
    
    def find_files(self) -> List[str]:
        """Find files based on the added filters"""
        matched_files = []
        for root, _, files in os.walk(self._directory):
            for filename in files:
                filepath = os.path.join(root, filename)
                if all(f.match(filepath) for f in self._filters):
                    matched_files.append(filepath)
        return matched_files
