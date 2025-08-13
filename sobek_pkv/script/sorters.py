import csv
import time


#=========================================================================================
# return a list that is sorted in alphabetical order by the Flag (third item in the tuple)
def sort_items(items):
    # remove the following 2 lines if inpatient
    print('sorting directories...')
    time.sleep(0.5)

    return sorted(items, key=lambda x: x[2])                                    # lambda functions deserver more love

#=========================================================================================
# create a csv file from a list of tuples
# the columns are: Path, Name, Flag
def write_csv(items, filename):
    # remove the following 2 lines if inpatient
    print('creating csv file...')
    time.sleep(0.5)

    with open(filename, "w", newline="", encoding="utf-8") as f:                # open CSV file for writing
        writer = csv.writer(f)                                                  # create CSV writer object
        writer.writerow(["Path", "Name", "Flag"])
        for row in items:
            writer.writerow(row)                                                # write each item to the CSV
    print(f"CSV succesfully created {filename}")                                # output for user experience