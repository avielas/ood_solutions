from abc import ABC, abstractmethod


class FileFilter(ABC):
    @abstractmethod
    def match(self, fullpath: str) -> bool:
        """Check if the file matches the filter condition"""
        pass
