from file_finder import FileFinder
from size_filter import SizeFilter
from extension_filter import ExtensionFilter
from name_pattern_filter import NamePatternFilter
from modification_time_filter import ModificationTimeFilter


def main():
    # Use case 1: Find all files over 5 MB
    print("=== Finding files over 5 MB ===")
    finder1 = FileFinder(".")
    finder1.add_filter(SizeFilter(5 * 1024 * 1024))  # 5 MB in bytes
    large_files = finder1.find_files()
    for file in large_files:
        print(f"  {file}")
    
    # Use case 2: Find all XML files
    print("\n=== Finding all XML files ===")
    finder2 = FileFinder(".")
    finder2.add_filter(ExtensionFilter("xml"))
    xml_files = finder2.find_files()
    for file in xml_files:
        print(f"  {file}")
    
    # Combined filters: Find XML files over 1 MB
    print("\n=== Finding XML files over 1 MB ===")
    finder3 = FileFinder(".")
    finder3.add_filter(ExtensionFilter("xml"))
    finder3.add_filter(SizeFilter(1 * 1024 * 1024))  # 1 MB in bytes
    large_xml_files = finder3.find_files()
    for file in large_xml_files:
        print(f"  {file}")
    
    # Use case 4: Find files matching pattern (e.g., test_*.py)
    print("\n=== Finding files matching pattern 'test_.*\\.py' ===")
    finder4 = FileFinder(".")
    finder4.add_filter(NamePatternFilter(r"test_.*\.py"))
    test_files = finder4.find_files()
    for file in test_files:
        print(f"  {file}")
    
    # Use case 5: Find files modified in last 7 days
    print("\n=== Finding files modified in last 7 days ===")
    finder5 = FileFinder(".")
    finder5.add_filter(ModificationTimeFilter(7))
    recent_files = finder5.find_files()
    for file in recent_files:
        print(f"  {file}")
    
    # Advanced: PDF files modified in last 2 days
    print("\n=== Finding PDF files modified in last 2 days ===")
    finder6 = FileFinder(".")
    finder6.add_filter(ExtensionFilter("pdf"))
    finder6.add_filter(ModificationTimeFilter(2))
    recent_pdfs = finder6.find_files()
    for file in recent_pdfs:
        print(f"  {file}")


if __name__ == "__main__":
    main()
