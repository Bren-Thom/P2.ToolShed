#rename_files.py

import os 
#Asking the user for the file pathway 
folder_path = input("Please enther the full path to the file in which you want to be renamed: ").strip()
#Checks to make sure the file is real 
if not os.path.exists(folder_path):
  print("The folder path you provided was not found. Please check again.")
  exit()
#Asking for what the new base name will be
base_name = input("Please enter a base name you want to use. For example, use 'Photo_'.").strip()
#Collects a list of every file in the folder
files = os.listdir(folder_path)
#Make sure we are only collecting files
files = [f for f in files if os.path.isfile(os.path.join(folder_path, f))]
#Sorts them
files.sort()


for i, filename in enumerate(files, start=1):
  file_ext = os.path.splitext(filename)[1]
  new_name = f"{base_name}{i:03}{file_ext}"
  
  old_path = os.path.join(folder_path, filename)
  new_path = os.path.join(folder_path, new_name)

  os.rename(old_path, new_path)
  print(f"✅ Renamed: {filename} → {new_name}")

print("\n🎉 All files renamed successfully!")
