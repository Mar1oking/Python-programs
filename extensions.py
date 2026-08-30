file = {
".gif": "image/gif",
".jpg": "image/jpeg",
".jpeg": "image/jpeg",
".png": "image/png",
".pdf": "application/pdf",
".txt": "text/plain",
".zip": "application/zip"
}

user = input("File name: ").strip().lower()

for extension in file:
    if user.endswith(extension):
        print(file[extension])
        break
else:
    print("application/octet-stream")
