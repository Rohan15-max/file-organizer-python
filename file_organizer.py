import os
import shutil

# folder path (change this to your folder)
folder_path = "test_folder"

# file type folders
file_types = {
    "Images": [".jpg", ".png", ".jpeg"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".mkv"],
    "Others": []
}

# create folders if not exist
for folder in file_types:
    path = os.path.join(folder_path, folder)
    if not os.path.exists(path):
        os.makedirs(path)

# organize files
for file in os.listdir(folder_path):
    file_path = os.path.join(folder_path, file)

    if os.path.isfile(file_path):
        ext = os.path.splitext(file)[1]

        moved = False

        for folder, extensions in file_types.items():
            if ext in extensions:
                shutil.move(file_path, os.path.join(folder_path, folder, file))
                moved = True
                break

        if not moved:
            shutil.move(file_path, os.path.join(folder_path, "Others", file))

print("Files organized successfully!")