import os
print("Welcome to ATB CORP File Management System")
print("Please select an option from the menu below: ")
print("1. Open a file and read its contents")
print("2. Read the contents of a file with split method")
print("3. Check if a file exists")
print("4. Create a new file and write into it")
print("5. Delete a file")
option = int(input("Enter your option: "))
if option == 1:
    file_name = input("Enter the name of the file you want to open: ")
    if os.path.exists(file_name):
        with open(file_name, "r") as file:
            item = file.read()
            print(item)
        file.close()
    else:
        print("The file does not exist")
elif option == 2:
    file_name2 = input("Enter the name of the file you want to read: ")
    with open(file_name2, "r") as file:
        data = file.readlines()
        print("Words in this file are:", data)
    file.close()
elif option == 3:
    file_name3 = input("Enter the name of the file you want to check: ")
    if os.path.exists(file_name3):
        print("The file exists")
    else:
        print("The file does not exist")
elif option == 4:
    new_file_name = input("Enter the name of the new file you want to create: ")
    data1 = open(new_file_name, "x")
    data1.close()
    content = input("Enter the content you want to write into the file: ")
    with open(new_file_name, "w") as file:
        file.write(content)
    file.close()
elif option == 5:
    choose_dir = input("Do you want to delete a file or a directory? (file/directory): ")
    if choose_dir == "file":
        file_name4 = input("Enter the name of the file you want to delete: ")
        os.remove(file_name4)
    elif choose_dir == "directory":
        dir_name = input("Enter the name of the directory you want to delete: ")
        os.rmdir(dir_name)
    else:
        print("Invalid option")
else:
    print("Invalid option")