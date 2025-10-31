import os
import re
from file_filter import FileFilter


class NamePatternFilter(FileFilter):
    def __init__(self, pattern: str):
        self.pattern = re.compile(pattern)

    def match(self, file_path: str) -> bool:
        """Check if filename matches the regex pattern"""
        return self.pattern.match(os.path.basename(file_path)) is not None
