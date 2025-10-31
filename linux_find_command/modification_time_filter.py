import os
from datetime import datetime, timedelta
from file_filter import FileFilter


class ModificationTimeFilter(FileFilter):
    def __init__(self, days: int):
        self.days = days

    def match(self, file_path: str) -> bool:
        """Check if file was modified within the specified number of days"""
        try:
            mod_time = datetime.fromtimestamp(os.path.getmtime(file_path))
            return datetime.now() - mod_time <= timedelta(days=self.days)
        except OSError:
            return False
