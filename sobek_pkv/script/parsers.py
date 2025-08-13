import smbclient
import time

#=========================================================================================
# Recursively scans an SMB dir and returns a list of tuples:
# path, is_dir, size). For folders, size is 0.
def scan_directory(smb_path):

    items = []

    try:

        entries = smbclient.scandir(smb_path)                               # list directory entries in the SMB path (files and folders)
        for entry in entries:
            entry_path = smb_path.rstrip('/') + '/' + entry.name
                        # build full path
            try:

                if entry.is_dir():                                          
                    items.append((entry_path, True, 0))                     # add directory to list with size 0
                    items.extend(scan_directory(entry_path))                # recursively scan the dire
                else:
                    size = entry.stat().st_size                             # get file size in bytes
                    items.append((entry_path, False, size))   
                                  # add file into list with size info
            except Exception as e:
                print(f"An error occured while processing {entry_path}: {e}")
                continue

    except Exception as e:
        print(f"Could not access {smb_path}: {e}")
    
    return items


#=========================================================================================
# Assigns the flag 'EMPTY' to empty folders and 'EXCEEDED' to files larger
# than the given size limit. Returns a list of tuples: (path, name, flag).
def assign_flags(items, size_limit):

    # remove the following 2 lines if inpatient
    print('flagging directories...')
    time.sleep(0.5)

    flagged = []

    for path, is_dir, size in items:
        
        if is_dir:                                                                              # the item is an directory
            try:
                if len(smbclient.listdir(path)) == 0:                                           # directory is empty
                    flagged.append((path, path.rstrip("/\\").split("/")[-1], "EMPTY"))          # add empty folder to flagged list
            except Exception as e:
                print(f"An error occured while flagging files: {e}")
                continue

        else:                                                                                   # the item is an file
            if size > size_limit:                                                               
                flagged.append((path, path.rstrip("/\\").split("/")[-1], "EXCEEDED"))           # add large file to flagged list

    return flagged