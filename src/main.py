import sys
import os
import shutil
from textnode import TextNode, TextType
from block_markdown import markdown_to_html_node, extract_title

def clean_directory(path):
    if not os.path.exists(path):
        return
    for item in os.listdir(path):
        full_path = os.path.join(path, item)

        if os.path.isfile(full_path) or os.path.islink(full_path):
            os.remove(full_path)
        else:
            shutil.rmtree(full_path)

def copy_recursive(src, dst):
    os.makedirs(dst, exist_ok=True)

    for item in os.listdir(src):
        src_path = os.path.join(src, item)
        dst_path = os.path.join(dst, item)

        if os.path.isfile(src_path):
            print(f"Copying file: {src_path} --> {dst_path}")
            shutil.copy2(src_path, dst_path)
        else:
            print(f"Entering directory: {src_path}")
            os.makedirs(dst_path, exist_ok=True)
            copy_recursive(src_path, dst_path)

def build_static_to_public(static_dir="static", public_dir="public"):
    print(f"Cleaning destination directory: {public_dir}")
    clean_directory(public_dir)

    print(f"Copying from {static_dir} to {public_dir}")
    copy_recursive(static_dir, public_dir)

    print("Copy Complete")


def generate_page(from_path, template_path, dest_path, basepath):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    with open(from_path, "r", encoding="utf-8") as f:
        markdown = f.read()
    
    with open(template_path, "r", encoding="utf-8") as f:
        template = f.read()

    html_node = markdown_to_html_node(markdown)
    content_html = html_node.to_html()

    title = extract_title(markdown)

    full_html = template.replace("{{ Title }}", title).replace("{{ Content }}", content_html)
    full_html = full_html.replace('href="/', f'href="{basepath}')
    full_html = full_html.replace('src="/', f'src="{basepath}')

    dest_dir = os.path.dirname(dest_path)
    if dest_dir:
        os.makedirs(dest_dir, exist_ok=True)

    with open(dest_path, "w", encoding="utf-8") as f:
        f.write(full_html)

def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    for entry in os.listdir(dir_path_content):
        src_path = os.path.join(dir_path_content, entry)
        dest_path = os.path.join(dest_dir_path, entry)

        if os.path.isdir(src_path):
            generate_pages_recursive(src_path, template_path, dest_path, basepath)

        elif entry.endswith(".md"):
            html_dest = dest_path[:-3] + ".html"

            generate_page(src_path, template_path, html_dest, basepath)


def main():
    if len(sys.argv) > 1:
        basepath = sys.argv[1]
    else:
        basepath = "/"

    build_static_to_public("static", "docs")

    generate_pages_recursive("content", "template.html", "docs", basepath)

if __name__ == "__main__":
    main()