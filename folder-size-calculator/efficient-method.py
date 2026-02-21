import os

def folder_size(path):
    size=0
    try:
        # used scandir instead of listdir
        '''
            scandir returns an iterator of DirEntry objects representing
                 the entries (files and folders) inside the given directory

            Each DirEntry object: Knows its name, Knows its full path,
                    Can directly tell if it is a file or directory,
                          Provides fast access to metadata
        '''
        # faster than os.listdir() because it avoids extra system calls when checking file types

        for item in os.scandir(path):
        
            #if file, add its size
            if item.is_file():
                size += item.stat().st_size

            #if folder, call this function again for that folder size
            elif item.is_dir():
                size += folder_size(item.path)

    except PermissionError:
        print("Permission denied")
        return 0
    
    return size


output = folder_size(r"C:\Users\abhay\OneDrive\Desktop\2026") 
# use rawstring , because \ can break things in path

print(f"Folder Size : {output} Bytes.")