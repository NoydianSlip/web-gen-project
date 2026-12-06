import shutil
import os

def copy_static_to_public(source, destination):

    if not os.path.exists(destination):
        os.mkdir(destination)

    for item in os.listdir(source):

        item_path = os.path.join(source, item)
        destination_path = os.path.join(destination, item)
        print(item_path)
        print(destination_path)
        
        if os.path.isfile(item_path):
            shutil.copy(item_path, destination_path)

        else:
            copy_static_to_public(item_path, destination_path)

