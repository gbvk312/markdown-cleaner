import re
from typing import List

class MarkdownCleaner:
    @staticmethod
    def clean_text(text: str) -> str:
        """
        Cleans markdown text by applying various formatting rules.
        """
        lines = text.splitlines()
        
        # 1. Strip trailing whitespace from each line
        lines = [line.rstrip() for line in lines]
        
        # 2. Format headings (ensure exactly one space after #)
        cleaned_lines = []
        for line in lines:
            if line.startswith('#'):
                # Match heading hashes and text
                match = re.match(r'^(#+)\s*(.*)', line)
                if match:
                    hashes, content = match.groups()
                    if content:
                        line = f"{hashes} {content}"
                    else:
                        line = hashes # Empty heading
            cleaned_lines.append(line)
        lines = cleaned_lines
        
        # 3. Collapse consecutive empty lines to a single empty line
        final_lines: List[str] = []
        for i, line in enumerate(lines):
            if line == '':
                if i > 0 and final_lines[-1] == '':
                    continue # Skip duplicate empty lines
            final_lines.append(line)
            
        # 4. Remove leading/trailing empty lines from the document entirely
        while final_lines and final_lines[0] == '':
            final_lines.pop(0)
        while final_lines and final_lines[-1] == '':
            final_lines.pop()
            
        # Join and add a single EOF newline
        result = '\n'.join(final_lines)
        if result:
            result += '\n'
            
        return result

    @classmethod
    def process_file(cls, filepath: str) -> bool:
        """
        Reads, cleans, and rewrites the markdown file in place.
        Returns True if the file was modified, False otherwise.
        """
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
            
        cleaned = cls.clean_text(content)
        
        if content != cleaned:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(cleaned)
            return True
            
        return False
