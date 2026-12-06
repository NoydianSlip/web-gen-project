from markdown_to_html import markdown_to_html_node
import os
from pathlib import Path

def extract_title(markdown):
    split_lines = markdown.split("\n")

    for line in split_lines:
        if line.startswith("# "):
            return line.strip("# ")
        
    raise Exception("no title found")

def generate_page(from_path, template_path, dest_path):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")

    with open(from_path) as from_path_mdfile:
        read_from_path = from_path_mdfile.read()

    with open(template_path) as template_path_tmpfile:
        read_template_path = template_path_tmpfile.read()

    html = markdown_to_html_node(read_from_path).to_html()
    title = extract_title(read_from_path)
    content = html

    first_replace = read_template_path.replace("{{ Title }}", title)
    final_page = first_replace.replace("{{ Content }}", content)

    os.makedirs(os.path.dirname(dest_path), exist_ok=True)

    with open(dest_path, mode="w") as dest_path_file:
        dest_path_file.write(final_page)

def generate_pages_recursive(dir_path_content, template_path, dest_dir_path):
    for item in os.listdir(dir_path_content):
        source_path = os.path.join(dir_path_content, item)
        destination_path = os.path.join(dest_dir_path, item)
        if os.path.isfile(source_path):
            generate_page(source_path, template_path, Path(destination_path).with_suffix(".html"))
        else:
            generate_pages_recursive(source_path, template_path, destination_path)
