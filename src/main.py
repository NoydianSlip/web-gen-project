from copystatic import copy_static_to_public
from generate_page import generate_pages_recursive
import shutil, os

def main():

    source = "static"
    destination = "public"
    if os.path.exists(destination):
        shutil.rmtree(destination)
    copy_static_to_public(source, destination)

    generate_pages_recursive("content", "template.html", "public")

main()
