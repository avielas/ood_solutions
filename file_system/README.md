# File System Design

## Problem Statement

Design an in-memory file system that supports standard file and directory operations.

### Requirements

1. Support creating and deleting files and directories
2. Implement read and write operations for file content
3. List contents of directories
4. Search for files by extension
5. Check if files/directories exist
6. Handle path resolution (absolute paths, `./`, `../`)
7. Use Singleton pattern for the file system instance

### Tasks

1. Design the classes and relationships
2. Implement the core functionality
3. Demonstrate usage with examples

## Solution

An in-memory file system implementation demonstrating object-oriented design principles.

## Features

- **Create/Delete**: Files and directories
- **Read/Write**: File content operations
- **List**: View entries in directories
- **Search**: Find files by extension
- **Exists**: Check if file/directory exists
- **Path Resolution**: Handle absolute paths, `./`, `../`

## Core Classes

### Entry (Abstract Base Class)
- Base class for all file system entries
- Tracks: path, permissions, timestamps
- Abstract method: `calculate_size()`

### File (extends Entry)
- Represents a file with content
- Operations: read, write
- Tracks: extension, text content

### Directory (extends Entry)
- Container for files and subdirectories
- Operations: add/remove entries, list contents
- Recursive size calculation

### FileSystem (Singleton)
- Main interface for all operations
- Single instance manages entire file system
- Root directory at `/`

## Design Patterns

- **Singleton**: FileSystem ensures single instance
- **Composite**: Directory contains Entry objects (files/directories)
- **Template Method**: Entry defines abstract calculate_size()

## Usage

```python
from file_system import FileSystem

fs = FileSystem()

# Create directory
fs.create_directory("/home/user/docs")

# Create file with content
fs.create_file("/home/user/docs/file.txt", "Hello!")

# Read file
content = fs.read_file("/home/user/docs/file.txt")

# List entries
files = fs.list_entries("/home/user/docs")

# Search by extension
txt_files = fs.search_files_by_extension("txt", "/home")

# Check existence
exists = fs.exists("/home/user/docs/file.txt")

# Delete
fs.remove_file("/home/user/docs/file.txt")
fs.remove_directory("/home/user/docs")
```

## Relationships

- **Inheritance**: File and Directory inherit from Entry
- **Composition**: Directory contains Entry objects
- **Association**: FileSystem manages Directory tree
