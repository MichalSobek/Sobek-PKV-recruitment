#=========================================================================================
# Fuction for user input
# Hopefully improved user experience
def get_input():
    print(
    "=================================================================================\n"
    "Script for parsing and reporting on files & folders in SMB directories\n"
    "================================================================================="
    )

    server_ip = input('Plese enter your SMB Server IP: ')
    share_file = input('Plese enter your SMB Server shared folder: ')
    username = input('Plese enter your SMB Server username (pres enter for guest): ')
    password = input('Plese enter your SMB Server password (pres enter for guest): ')     

    if input('Do you want to proceed with the provided credentials? (y/n): ') == 'y':
        print('=================================================================================')
        return {'server_ip': server_ip, 
                'share_file': share_file, 
                'username': username, 
                'password': password
            }
    else:
        print('=================================================================================')
        return False
