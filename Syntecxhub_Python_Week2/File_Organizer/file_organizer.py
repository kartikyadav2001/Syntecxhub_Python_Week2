import os
import shutil

def organize(folder_path, dry_run=False):
    for file in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file)
        if os.path.isfile(file_path):
            ext = file.split(".")[-1]
            target_dir = os.path.join(folder_path, ext.upper())

            if not os.path.exists(target_dir):
                os.mkdir(target_dir)

            target_path = os.path.join(target_dir, file)

            if dry_run:
                print(f"[DRY RUN] Move {file} -> {target_dir}")
            else:
                shutil.move(file_path, target_path)
                print(f"Moved {file} -> {target_dir}")

if __name__ == "__main__":
    folder = input("Enter folder path: ")
    mode = input("Dry run? (yes/no): ").lower() == "yes"
    organize(folder, mode)
