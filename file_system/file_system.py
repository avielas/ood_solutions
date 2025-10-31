import re
from typing import List, Optional
from directory import Directory
from file import File


class FileSystem:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.root = Directory("/")
        return cls._instance
    
    def _resolve_path(self, fullpath: str) -> List[str]:
        """Handle paths: absolute, slashes, '/../', './' etc"""
        fullpath = fullpath.strip()
        parts = re.split(r'/+', fullpath)
        parts = [p for p in parts if p and p != '.']
        
        resolved = []
        for part in parts:
            if part == '..':
                if resolved:
                    resolved.pop()
            else:
                resolved.append(part)
        return resolved
    
    def _navigate_to_parent(self, fullpath: str) -> tuple[Optional[Directory], str]:
        """Navigate to parent directory and return (parent_dir, entry_name)"""
        parts = self._resolve_path(fullpath)
        if not parts:
            return None, ""
        
        current = self.root
        for part in parts[:-1]:
            entry = current.get_entry(part)
            if not entry or not isinstance(entry, Directory):
                return None, ""
            current = entry
        
        return current, parts[-1]
    
    def create_file(self, fullpath: str, text: str = "") -> bool:
        parent, filename = self._navigate_to_parent(fullpath)
        if not parent or parent.get_entry(filename):
            return False
        
        extension = filename.split('.')[-1] if '.' in filename else ""
        file = File(fullpath, extension, text)
        parent.add_entry(filename, file)
        return True
    
    def create_directory(self, fullpath: str) -> bool:
        parts = self._resolve_path(fullpath)
        if not parts:
            return False
        
        current = self.root
        current_path = ""
        for part in parts:
            current_path += "/" + part
            entry = current.get_entry(part)
            if entry:
                if not isinstance(entry, Directory):
                    return False
                current = entry
            else:
                new_dir = Directory(current_path)
                current.add_entry(part, new_dir)
                current = new_dir
        return True
    
    def remove_file(self, fullpath: str) -> bool:
        parent, filename = self._navigate_to_parent(fullpath)
        if not parent:
            return False
        entry = parent.get_entry(filename)
        if entry and isinstance(entry, File):
            return parent.remove_entry(filename)
        return False
    
    def remove_directory(self, fullpath: str) -> bool:
        parent, dirname = self._navigate_to_parent(fullpath)
        if not parent:
            return False
        entry = parent.get_entry(dirname)
        if entry and isinstance(entry, Directory):
            return parent.remove_entry(dirname)
        return False
    
    def list_entries(self, fullpath: str = "/") -> List[str]:
        if fullpath == "/":
            return self.root.list_entries()
        
        parts = self._resolve_path(fullpath)
        current = self.root
        for part in parts:
            entry = current.get_entry(part)
            if not entry or not isinstance(entry, Directory):
                return []
            current = entry
        return current.list_entries()
    
    def read_file(self, fullpath: str) -> Optional[str]:
        parent, filename = self._navigate_to_parent(fullpath)
        if not parent:
            return None
        entry = parent.get_entry(filename)
        if entry and isinstance(entry, File):
            return entry.read()
        return None
    
    def write_file(self, fullpath: str, data: str) -> bool:
        parent, filename = self._navigate_to_parent(fullpath)
        if not parent:
            return False
        entry = parent.get_entry(filename)
        if entry and isinstance(entry, File):
            entry.write(data)
            return True
        return False
    
    def exists(self, fullpath: str) -> bool:
        if fullpath == "/":
            return True
        parent, name = self._navigate_to_parent(fullpath)
        return parent is not None and parent.get_entry(name) is not None
    
    def search_files_by_extension(self, extension: str, directory_path: str = "/") -> List[str]:
        """Search all files with given extension in directory and subdirectories"""
        results = []
        
        if directory_path == "/":
            current = self.root
        else:
            parts = self._resolve_path(directory_path)
            current = self.root
            for part in parts:
                entry = current.get_entry(part)
                if not entry or not isinstance(entry, Directory):
                    return []
                current = entry
        
        self._search_recursive(current, extension, directory_path, results)
        return results
    
    def _search_recursive(self, directory: Directory, extension: str, path: str, results: List[str]):
        for name, entry in directory.entries.items():
            entry_path = f"{path}/{name}" if path != "/" else f"/{name}"
            if isinstance(entry, File) and entry.extension == extension:
                results.append(entry_path)
            elif isinstance(entry, Directory):
                self._search_recursive(entry, extension, entry_path, results)
