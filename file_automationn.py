# =====================================================
# Internship Task 1
# File Handling, Automation and Exception Handling
# =====================================================

import os
import shutil
import csv

try:
    # -----------------------------------------------
    # STEP 1: Create and Write to a Text File
    # -----------------------------------------------
    print("Creating text file...")

    with open("sample.txt", "w") as file:
        file.write("Hello Internship!\n")
        file.write("This file is created using Python.\n")

    print("sample.txt created successfully.")

    # -----------------------------------------------
    # STEP 2: Read Text File
    # -----------------------------------------------
    print("\nReading text file:")

    with open("sample.txt", "r") as file:
        content = file.read()

    print(content)

    # -----------------------------------------------
    # STEP 3: Create and Write CSV File
    # -----------------------------------------------
    print("Creating CSV file...")

    data = [
        ["ID", "Name", "Department"],
        [101, "John", "IT"],
        [102, "Alice", "HR"],
        [103, "Bob", "Finance"]
    ]

    with open("employees.csv", "w", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerows(data)

    print("employees.csv created successfully.")

    # -----------------------------------------------
    # STEP 4: Read CSV File
    # -----------------------------------------------
    print("\nReading CSV file:")

    with open("employees.csv", "r") as csvfile:
        reader = csv.reader(csvfile)

        for row in reader:
            print(row)

    # -----------------------------------------------
    # STEP 5: Rename File
    # -----------------------------------------------
    os.rename("sample.txt", "renamed_sample.txt")
    print("\nFile renamed to renamed_sample.txt")

    # -----------------------------------------------
    # STEP 6: Move File to New Folder
    # -----------------------------------------------
    folder_name = "Backup"

    if not os.path.exists(folder_name):
        os.mkdir(folder_name)

    shutil.move("renamed_sample.txt",
                os.path.join(folder_name,
                             "renamed_sample.txt"))

    print("File moved to Backup folder.")

    # -----------------------------------------------
    # STEP 7: Delete CSV File
    # -----------------------------------------------
    os.remove("employees.csv")

    print("employees.csv deleted successfully.")

# ---------------------------------------------------
# Exception Handling
# ---------------------------------------------------
except FileNotFoundError:
    print("Error: File not found.")

except PermissionError:
    print("Error: Permission denied.")

except Exception as e:
    print("An unexpected error occurred:", e)

finally:
    print("\nProgram execution completed.")