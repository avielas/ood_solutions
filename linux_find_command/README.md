# Linux Find Command API

## Problem Statement

**From Amazon Interview**

Implement linux find command as API in python.

The API will support finding files that:
* Files that have a given size requirement.
* Files with a certain naming pattern

### Initial Use Cases

Focus on 2 uses cases at first:
1. Find all files over 5 MB somewhere under a directory.
2. Find all XML files somewhere under a directory.

### Requirements

Create a library that lets me do this easily.

Keep in mind that the above are just 2 uses cases and that the library should be flexible.

**Think about extensibility** - for example to support finding all PDF files modified less than 2 days ago shouldn't require re-architecture of the code.

### Tasks

1. Design the classes and/or interfaces.
2. Implement the core components.
3. Write out the code snippets showing how you would use this library.

## Solution

### UML Class Diagram

See [class_diagram.puml](class_diagram.puml) for the complete class diagram.

**Key Relationships:**
- FileFilter is the abstract base class
- Four concrete filters inherit from FileFilter
- FileFinder aggregates multiple FileFilter instances (0..*)
- Strategy Pattern: Filters are interchangeable algorithms

### Core Classes

1. **FileFilter (Abstract Base Class)**
   - Abstract method: `match(fullpath: str) -> bool`
   - Base interface for all filter implementations

2. **FileFinder**
   - Manages directory traversal and filter application
   - Methods: `add_filter()`, `find_files()`
   - Uses Strategy pattern with FileFilter

3. **SizeFilter (extends FileFilter)**
   - Filters files by size threshold
   - Constructor: `__init__(size_in_bytes: int)`

4. **ExtensionFilter (extends FileFilter)**
   - Filters files by extension
   - Constructor: `__init__(extension: str)`

5. **NamePatternFilter (extends FileFilter)**
   - Filters files by regex pattern matching
   - Constructor: `__init__(pattern: str)`

6. **ModificationTimeFilter (extends FileFilter)**
   - Filters files by modification time
   - Constructor: `__init__(days: int)`

### Design Patterns

- **Strategy Pattern**: FileFilter defines the interface, concrete filters implement different strategies
- **Composite Pattern**: Multiple filters can be combined using `add_filter()`
- **Open/Closed Principle**: Easy to add new filters without modifying existing code

### Usage

```python
from file_finder import FileFinder
from size_filter import SizeFilter
from extension_filter import ExtensionFilter

# Find all files over 5 MB
finder = FileFinder(".")
finder.add_filter(SizeFilter(5 * 1024 * 1024))
large_files = finder.find_files()

# Find all XML files
finder = FileFinder(".")
finder.add_filter(ExtensionFilter("xml"))
xml_files = finder.find_files()

# Combine filters: XML files over 1 MB
finder = FileFinder(".")
finder.add_filter(ExtensionFilter("xml"))
finder.add_filter(SizeFilter(1 * 1024 * 1024))
results = finder.find_files()

# Find files matching pattern (e.g., test_*.py)
finder = FileFinder(".")
finder.add_filter(NamePatternFilter(r"test_.*\.py"))
test_files = finder.find_files()

# Find files modified in last 7 days
finder = FileFinder(".")
finder.add_filter(ModificationTimeFilter(7))
recent_files = finder.find_files()

# PDF files modified in last 2 days
finder = FileFinder(".")
finder.add_filter(ExtensionFilter("pdf"))
finder.add_filter(ModificationTimeFilter(2))
recent_pdfs = finder.find_files()
```

### Extensibility

Adding new filters is straightforward. Example - filter by file permissions:

```python
import os
import stat
from file_filter import FileFilter

class PermissionFilter(FileFilter):
    def __init__(self, mode: int):
        self._mode = mode
    
    def match(self, fullpath: str) -> bool:
        return os.stat(fullpath).st_mode & self._mode
```

### Project Structure

```
linux_find_command/
├── file_filter.py              # Abstract base class
├── file_finder.py              # Main finder implementation
├── size_filter.py              # Size-based filter
├── extension_filter.py         # Extension-based filter
├── name_pattern_filter.py      # Regex pattern filter
├── modification_time_filter.py # Modification time filter
├── main.py                     # Usage examples
├── class_diagram.puml          # UML class diagram
└── README.md                   # This file
```
