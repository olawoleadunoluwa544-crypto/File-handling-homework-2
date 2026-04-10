import os

with open("sample.txt", "w") as f:
    f.write("Hello, I am Roy. I am in class 8 and I am the class monitor.\n")

with open("sample.txt", "r") as f:
    content = f.read()
    words = content.split()
    print(words)

if os.path.exists("My_File.txt"):
    print("My_File.txt exists.")
else:
    print("My_File.txt does not exist.")

if not os.path.exists("My_File.txt"):
    with open("My_File.txt", "w") as f:
        f.write("Hello, I am Roy. This is my new file.\n")
    print("My_File.txt created.")
else:
    print("My_File.txt already exists.")

if os.path.exists("sample.txt"):
    os.remove("sample.txt")
    print("sample.txt deleted.")
else:
    print("sample.txt does not exist.")
