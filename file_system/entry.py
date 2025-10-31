from abc import ABC, abstractmethod
from datetime import datetime


class Entry(ABC):
    def __init__(self, fullpath: str):
        self._fullpath = fullpath
        self._permissions = "rwx"
        self._created_at = datetime.now().timestamp()
        self._modified_at = self._created_at
    
    @abstractmethod
    def calculate_size(self) -> int:
        raise NotImplementedError("Subclasses must implement calculate_size")
    
    @property
    def permissions(self) -> str:
        return self._permissions
    
    @permissions.setter
    def permissions(self, permissions: str):
        self._permissions = permissions
    
    @property
    def fullpath(self) -> str:
        return self._fullpath
    
    @property
    def modified_at(self) -> float:
        return self._modified_at
    
    @modified_at.setter
    def modified_at(self, timestamp: float):
        self._modified_at = timestamp
