import re
import os

def convert_caption_blocks(md_text):
    pattern = r""">
    
\[!caption ?\]
    
\s*> !
    
\[
    
\[(.*?)\|(\d+)\]
    
\]
    
\s*> (.+)"""
    return re.sub(
        pattern,
        r'<figure>\n  <img src="../../Photographs/BlackEncore/\1" alt="\3" width="\2">\n  <figcaption>\3</figcaption>\n</figure>',
        md_text
    )

def process_markdown_files(folder):
    for root, _, files in os.walk(folder):
        for file in files:
            if file.endswith(".md"):
                path = os.path.join(root, file)
                with open(path, "r", encoding="utf-8") as f:
                    content = f.read()
                new_content = convert_caption_blocks(content)
                with open(path, "w", encoding="utf-8") as f:
                    f.write(new_content)

# Replace with your actual docs folder
process_markdown_files("docs")
