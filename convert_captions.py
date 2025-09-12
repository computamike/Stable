import re
import os

def convert_obsidian_captions(md_text):
    # Matches [!caption] blocks followed by image and caption lines
    pattern = r'\[!caption\]\s*\n!\[\[(.*?)\|(\d+)\]\]\s*\n(.+)'
    
    def replacer(match):
        image_path = match.group(1)
        width = match.group(2)
        caption = match.group(3)
        return (
            f'<figure>\n'
            f'  <img src="{image_path}" alt="{caption}" width="{width}">\n'
            f'  <figcaption>{caption}</figcaption>\n'
            f'</figure>'
        )
    
    return re.sub(pattern, replacer, md_text)

def process_markdown_files(folder):
    for root, _, files in os.walk(folder):
        for file in files:
            if file.endswith(".md"):
                path = os.path.join(root, file)
                with open(path, "r", encoding="utf-8") as f:
                    content = f.read()
                new_content = convert_obsidian_captions(content)
                with open(path, "w", encoding="utf-8") as f:
                    f.write(new_content)

# Replace with your actual docs folder
process_markdown_files("docs")
