import os
from file_filter import FileFilter


class SizeFilter(FileFilter):
    def __init__(self, size_in_bytes: int):
        self._size_in_bytes = size_in_bytes
    
    def match(self, fullpath: str) -> bool:
        """Check if file size is greater than specified size"""
        try:
            return os.path.getsize(fullpath) > self._size_in_bytes
        except OSError:
            return False
