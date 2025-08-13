===================================================================================================
Description
This Python script connects to an external SMB storage (smb://) and:
1. Lists all empty directories and marks them with the flag "EMPTY".
2. Lists all files larger than 500 MB and marks them with the flag "EXCEEDED".
3. Sorts the results alphabetically by the Flag column.
4. Exports the results into a .csv file with the following columns:
   - Path — full path to the folder or file (as seen from the SMB perspective).
   - Name — name of the folder or file (last part of the path).
   - Flag — "EMPTY" for empty folders, "EXCEEDED" for large files.

Example CSV Output:
| Path                                    | Name      | Flag    |
|-----------------------------------------|-----------|----------|
| \\192.168.1.204\smbshare\empty3         | empty3    | EMPTY    |
| \\192.168.1.204\smbshare\large.txt      | large.txt | EXCEEDED |

===================================================================================================

Requirements
- Python 3.9+
- SMB protocol access to the target share
- Packages:
  - pysmbclient
  - smbprotocol

===================================================================================================

Installation
1. Clone the repository:
2. git clone https://github.com/
3. cd <script dir>

for Windows:
    4. python -m venv venv
    5. venv\Scripts\Activate.ps1   # for powershell
       venv\Scripts\activate.bat   # for cmd

for Linux/ MacOs:
    4. python3 -m venv venv
    5. source venv/bin/activate
    
6. pip install -r requirements.txt

===================================================================================================

Usage
1. run main.py
2. enter the login data

===================================================================================================

Additional notes
Ensure your SMB server is accessible and that you have permissions to read the directories/files.
The path in the CSV reflects how it is seen from the SMB perspective (e.g., \\192.168.1.204\smbshare\folder).
===================================================================================================
