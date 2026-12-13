# Writing to a file
with open("notes.txt", "w") as file:
    file.write("Python is easy to read.\n")

# Reading from a file safely
try:
    with open("notes.txt", "r") as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("The file does not exist.")

