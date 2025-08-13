import smbclient
from parsers import scan_directory, assign_flags
from sorters import sort_items, write_csv
from misc import get_input

def main():
    SIZE_LIMIT = 100 * 1024 * 1024      # change the first factor for MB limit

    # user input 
    user_input = get_input()
    if user_input == False:
        print('terminating script')
        return None
    
    # smb config
    smbclient.ClientConfig(username=user_input["username"], password=user_input["password"])   
    folder_path = rf"\\{user_input['server_ip']}\{user_input['share_file']}"
    

    scan = scan_directory(folder_path)
    flagged_files = assign_flags(scan, SIZE_LIMIT)
    sorted_files = sort_items(flagged_files)

    # printing the result into the console
    for path, name, flag in sorted_files:
        print(f"{path} - {name} - {flag}")
    print('=================================================================================')
   
    # creating an report.csv file from the result, if there is a result to begin with
    if len(sorted_files) >= 1:

        if input("Save output as an csv file? (y/n): ").strip().lower() == 'y':
            print('=================================================================================')
            write_csv(sorted_files, 'report.csv')
    else:
        print('No files Flagged, csv creation denied')



if __name__ == "__main__":
    main()