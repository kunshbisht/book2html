#!/Users/kunshmacbook/Documents/Python/book2html/venv/bin/python

from bs4 import BeautifulSoup, element
import sys
import os
import re

if len(sys.argv) < 2:
    print("Usage: python script.py <file_path>")
    sys.exit(1)

file_path = sys.argv[1]
if not os.path.isfile(file_path):
    print(f"Error: {file_path} is not a file.")
    sys.exit(1)

def html_to_markdown(raw_html: str) -> str:
    soup = BeautifulSoup(raw_html, "html.parser")

    meaningful_tags = ["h1","h2","h3","h4","h5","h6","p","ul","ol","li","img","strong","em","a"]

    def simplify(tag):
        for child in list(tag.children):
            if hasattr(child, "name") and child.name:
                simplify(child)
                if child.name not in meaningful_tags:
                    child.unwrap()

    simplify(soup)

    # Remove empty strings / whitespace-only nodes
    for elem in soup.find_all(string=True):
        if not elem.strip():
            elem.extract()

    def process_tag(node):
        # Base case: plain text
        if isinstance(node, element.NavigableString):
            return str(node) if node.get_text() not in '+-' else ''

        if node.name in ["h1","h2","h3","h4","h5","h6"]:
            level = int(node.name[1])
            content = "".join(process_tag(child) for child in node.children)
            return f"{'#'*level} {content.strip()}\n\n"

        elif node.name == "p":
            content = "".join(process_tag(child) for child in node.children)
            return f"{content.strip()}\n\n"

        elif node.name in ["strong","b"]:
            content = "".join(process_tag(child) for child in node.children)
            return f" **{content.strip()}** "

        elif node.name in ["em","i"]:
            content = "".join(process_tag(child) for child in node.children)
            return f" *{content.strip()}* "

        elif node.name == "ul":
            return "\n".join([f"- {process_tag(li).strip()}" for li in node.find_all("li", recursive=False)]) + "\n\n"

        elif node.name == "ol":
            return "\n".join([f"{i+1}. {process_tag(li).strip()}" for i, li in enumerate(node.find_all("li", recursive=False))]) + "\n\n"

        elif node.name == "a":
            if not node.has_attr("href") or node.get("href", "#") == "#":
                return "".join(process_tag(child) for child in node.children)
            href = node.get("href")
            content = "".join(process_tag(child) for child in node.children)
            return f"[{content.strip()}]({href})"

        elif node.name == "img":
            src = node.get("src", "")
            return f"\n\n![Image]({src})\n\n"

        else:
            # Fallback: recurse into children
            content = "".join(process_tag(child) for child in node.children)
            return content

    markdown = process_tag(soup)
    markdown = re.sub(r'\n{3,}', '\n\n', markdown)
    markdown = re.sub(r' +', ' ', markdown)
    return markdown

# Process single file
with open(file_path, "r", encoding="utf-8") as f:
    html_content = f.read()
    final_md = html_to_markdown(html_content)

out_path = os.path.splitext(file_path)[0] + ".md"
with open(out_path, "w", encoding="utf-8") as out_file:
    out_file.write(final_md)

print(f"Processed {file_path}. Output saved to {out_path}")
