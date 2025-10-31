from entry import Entry
from datetime import datetime


class File(Entry):
    def __init__(self, fullpath: str, extension: str, text: str = ""):
        super().__init__(fullpath)
        self._extension = extension
        self._text = text
    
    def write(self, data: str):
        self._text = data
        self.modified_at = datetime.now().timestamp()
    
    def read(self) -> str:
        return self._text
    
    def calculate_size(self) -> int:
        return len(self._text)
    
    @property
    def extension(self) -> str:
        return self._extension
