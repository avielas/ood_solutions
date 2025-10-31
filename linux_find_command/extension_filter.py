import os
from file_filter import FileFilter


class ExtensionFilter(FileFilter):
    def __init__(self, extension: str):
        self._extension = extension if extension.startswith('.') else f'.{extension}'
    
    def match(self, fullpath: str) -> bool:
        """Check if file has the specified extension"""
        _, ext = os.path.splitext(fullpath)
        return ext.lower() == self._extension.lower()
