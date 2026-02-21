import os

def folder_size(path):
    size=0
    try:
        for item in os.listdir(path):
            item_path = os.path.join(path, item)

            #if file, add its size
            if os.path.isfile(item_path):
                size+=os.path.getsize(item_path)

            #if folder, call this function again for that folder size
            elif os.path.isdir(item_path):
                size += folder_size(item_path)

    except PermissionError:
        print("Permission denied")
        return 0
    
    return size


output = folder_size(r"C:\Users\abhay\OneDrive\Desktop\2026") 
# use rawstring , because \ can break things in path

print(f"Folder Size : {output} Bytes.")