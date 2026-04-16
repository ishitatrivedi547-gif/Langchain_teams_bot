import os
import zipfile

app_package_dir = "appPackage"
output_file = "manifest.zip"

files_to_zip = [
    f
    for f in os.listdir(app_package_dir)
    if os.path.isfile(os.path.join(app_package_dir, f))
]

with zipfile.ZipFile(output_file, "w", zipfile.ZIP_DEFLATED) as zipf:
    for file in files_to_zip:
        file_path = os.path.join(app_package_dir, file)
        zipf.write(file_path, file)
        print(f"Added: {file}")

print(f"\nCreated: {output_file}")
print("Upload this file to Teams")
