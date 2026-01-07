import re

files_to_clean = [
    "analyseLexicalePLY.py",
    "analyseSyntaxiquePLY.py",
    "interfaceMiniPascal.py"
]

def clean_file(filename):
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()

    # Remove emojis (range of unicode characters)
    # This regex matches many common emoji ranges
    emoji_pattern = re.compile("[\U00010000-\U0010ffff]", flags=re.UNICODE)
    content = emoji_pattern.sub(r'', content)

    # Remove Python comments (lines starting with # or inline comments)
    # This is a simple regex approach. It might not handle # inside strings perfectly, 
    # but for this specific codebase based on previous reads, it should be fine.
    # We will iterate line by line to be safer.
    
    new_lines = []
    lines = content.split('\n')
    for line in lines:
        # Check if line is just a comment
        stripped = line.strip()
        if stripped.startswith('#'):
            continue
        
        # Remove inline comments, but be careful about # in strings used for colors like "#4CAF50"
        # A simple heuristic: if '#' is present, check if it's likely a color code or inside a quote.
        # Given the previous file reads, most comments are explicit.
        # The interface file has colors like bg="#4CAF50". We must preserve those.
        
        # Strategy: Match # not preceded by a quote or part of a string? 
        # Actually, simpler manual removal might be better or a more complex regex.
        # Let's try to remove only if there's a space before #, or if it's at the end.
        # But wait, looking at the files: 
        #   t_ignore = ' \t\r'  (no comment)
        #   p.font.color.rgb = ... (no comment)
        #   # comments are usually at start of line or distinct.
        
        # Let's do a basic pass: 
        # 1. Remove lines that are purely comments (ignoring whitespace).
        # 2. For inline comments, we need to be careful of the color codes in Tkinter.
        
        if '#' in line:
            # Check for hex color pattern
            if re.search(r'["\']#[0-9a-fA-F]{6}["\']', line):
                # Probably a color code, keep the line but look for actual comments after
                # This is getting tricky. Let's try to just remove full-line comments first
                # as requested "Enlève les commentaires". Usually means the explanatory text.
                pass
            else:
                # Split by # and take the first part, effectively removing inline comment
                # But we must ensure it's not inside a string.
                # Given the user's files from context:
                #   t.type = self.reserved.get(t.value, 'ID') # Pour distinguer...
                # This has a comment.
                
                # Simple parser:
                parts = line.split('#')
                # If the first part has an odd number of quotes, the # is likely inside a string.
                # (This is a simplified check).
                
                # Let's iterate through parts to find the real comment start.
                real_content = parts[0]
                comment_found = False
                
                quote_count_single = real_content.count("'")
                quote_count_double = real_content.count('"')
                
                if (quote_count_single % 2 == 0) and (quote_count_double % 2 == 0):
                    # Safe to assume the rest is a comment
                    line = parts[0]
                else:
                    # The # was inside a string (like a color or string literal)
                    # We keep the whole line or search for the next #
                    pass

        # Remove trailing whitespace
        line = line.rstrip()
        new_lines.append(line)

    # Reconstruct content
    # Remove Docstrings? User said "commentaires". 
    # Usually docstrings in PLY are functional (grammar rules). MUST NOT REMOVE DOCSTRINGS in PLY.
    # The grammar rules in `analyseSyntaxiquePLY.py` are in docstrings!
    # ''' block : ... ''' 
    # We must PRESERVE multi-line strings/docstrings used by PLY.
    
    output_content = "\n".join(new_lines)
    
    # Remove empty lines that resulted from removing comments?
    # Better to remove multiple consecutive empty lines.
    output_content = re.sub(r'\n\s*\n', '\n\n', output_content)

    with open(filename, 'w', encoding='utf-8') as f:
        f.write(output_content)
    print(f"Cleaned {filename}")

for f in files_to_clean:
    clean_file(f)
