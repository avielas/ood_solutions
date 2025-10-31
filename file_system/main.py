from file_system import FileSystem


def main():
    fs = FileSystem()
    
    # Create directories
    print("Creating directories...")
    fs.create_directory("/home/user/documents")
    fs.create_directory("/home/user/photos")
    
    # Create files
    print("\nCreating files...")
    fs.create_file("/home/user/documents/readme.txt", "Hello World!")
    fs.create_file("/home/user/documents/notes.txt", "My notes")
    fs.create_file("/home/user/photos/pic.jpg", "image_data")
    fs.create_file("/home/user/config.py", "config = {}")
    
    # List entries
    print("\nListing /home/user:")
    print(fs.list_entries("/home/user"))
    
    print("\nListing /home/user/documents:")
    print(fs.list_entries("/home/user/documents"))
    
    # Read file
    print("\nReading /home/user/documents/readme.txt:")
    print(fs.read_file("/home/user/documents/readme.txt"))
    
    # Write to file
    print("\nWriting to file...")
    fs.write_file("/home/user/documents/readme.txt", "Updated content!")
    print("After update:", fs.read_file("/home/user/documents/readme.txt"))
    
    # Check existence
    print("\nChecking existence:")
    print("/home/user exists:", fs.exists("/home/user"))
    print("/home/fake exists:", fs.exists("/home/fake"))
    
    # Search by extension
    print("\nSearching for .txt files:")
    print(fs.search_files_by_extension("txt", "/home"))
    
    # Delete file
    print("\nDeleting /home/user/documents/notes.txt...")
    fs.remove_file("/home/user/documents/notes.txt")
    print("Files in documents:", fs.list_entries("/home/user/documents"))
    
    # Delete directory
    print("\nDeleting /home/user/photos...")
    fs.remove_directory("/home/user/photos")
    print("Entries in /home/user:", fs.list_entries("/home/user"))
    
    # Test singleton
    print("\nTesting singleton pattern:")
    fs2 = FileSystem()
    print("Same instance:", fs is fs2)
    print("fs2 can see files:", fs2.list_entries("/home/user/documents"))


if __name__ == "__main__":
    main()
