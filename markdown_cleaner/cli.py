import argparse
import sys
import os
from markdown_cleaner.cleaner import MarkdownCleaner

def main():
    parser = argparse.ArgumentParser(description="Markdown Cleaner")
    parser.add_argument('files', metavar='FILE', type=str, nargs='+',
                        help='markdown files to clean')

    args = parser.parse_args()

    success = True
    for filepath in args.files:
        if not os.path.exists(filepath):
            print(f"Error: File '{filepath}' not found.")
            success = False
            continue

        try:
            modified = MarkdownCleaner.process_file(filepath)
            if modified:
                print(f"Cleaned: {filepath}")
            else:
                print(f"Already clean: {filepath}")
        except Exception as e:
            print(f"Failed to process '{filepath}': {e}")
            success = False

    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()
