from typing import Dict, List, Optional
from entry import Entry
from datetime import datetime


class Directory(Entry):
    def __init__(self, fullpath: str):
        super().__init__(fullpath)
        self.entries: Dict[str, Entry] = {}
    
    def add_entry(self, name: str, entry: Entry):
        self.entries[name] = entry
        self.modified_at = datetime.now().timestamp()
    
    def remove_entry(self, name: str) -> bool:
        if name in self.entries:
            del self.entries[name]
            self.modified_at = datetime.now().timestamp()
            return True
        return False
    
    def get_entry(self, name: str) -> Optional[Entry]:
        return self.entries.get(name)
    
    def list_entries(self) -> List[str]:
        return list(self.entries.keys())
    
    def calculate_size(self) -> int:
        return sum(entry.calculate_size() for entry in self.entries.values())
