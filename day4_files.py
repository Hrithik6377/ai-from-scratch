from pathlib import Path

file_path = Path("notes.txt")

with open(file_path, "w", encoding="utf-8") as f:
    f.write(" day 4 : learning file i/o\n")
    f.write("python saves data to disk.\n")

print("1. wrote intial notes to notes.txt")

with open(file_path, "a", encoding="utf-8") as f:
    f.write("this line was appended at the end.\n")

print("2. append a new line to notest.txt")

note = input("add your own note: ")
with open(file_path, "a", encoding="utf-8") as f:
    f.write(note + "\n")

print("\n -------reading notes.txt--------")
with open(file_path, "r", encoding="utf-8") as f:
    for line in f:
        print("line:", line.strip())


missing_file = Path("ghost.txt")

try:
    with open(missing_file, "r", encoding="utf-8") as f:
        print(f.read())
except FileNotFoundError :
    print("\n safe catch: ghost.txt does not exist yet! ")