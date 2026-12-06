from copystatic import copy_static_to_public
from generate_page import generate_pages_recursive
import shutil, os, sys

def main():

    if len(sys.argv) < 2:
        basepath = "/"

    else: 
        basepath = sys.argv[1]

    source = "static"
    destination = "docs"
    if os.path.exists(destination):
        shutil.rmtree(destination)
    copy_static_to_public(source, destination)

    generate_pages_recursive("content", "template.html", "docs", basepath)

main()
