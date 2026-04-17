from pathlib import Path

# Step 2: Define a custom folder in your Documents directory
output_dir = Path.home() / "Documents" / "Tolentino_Activity_5"
output_dir.mkdir(exist_ok=True)

# Step 3: Define the file path
file_path = output_dir / "Act5_example.txt"

# Step 4: Write text to the file
with open(file_path, "w", encoding="utf-8") as file:
    file.write("Hello, Welcome to Python Programming!\n")
    file.write("File saved safely with pathlib.")
    file.write("\nPython makes file handling easy!")

# Step 5: Confirm that the file is saved
print(f"File saved to: {file_path.resolve()}")
if file_path.exists():
    with open(file_path, "r", encoding="utf-8") as file:
        content = file.read()
        print("File content:\n", content)

    # Step 2: Read line-by-line
    with open(file_path, "r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, 1):
            if "Python" in line:
                words = line.split()
                print(f"Line {line_number} has {len(words)} words")
with open(file_path, "a", encoding="utf-8") as file:
    file.write("\nThis line was added!")

print("Data appended successfully.")
lines = [
    "\nSecond line added",
    "\nThird line added",
    "\nFourth line added"
]

with open(file_path, "a", encoding="utf-8") as file:
    file.writelines(lines)

print("Multiple lines appended successfully.")
# Step 1: Import additional libraries
from datetime import datetime
import shutil
from pathlib import Path

# Step 2: Define working directory
backup_dir = Path.home() / "Documents" / "PythonFiles"
backup_dir.mkdir(exist_ok=True)
SURNAME = "Tolentino"

# Step 3: Define a function to write a file with backup
def write_with_backup(filename: str, content: str):
    file_path = backup_dir / filename

    # Create backup if file exists
    if file_path.exists():
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_path = file_path.with_name(
            f"{file_path.stem}_{SURNAME}_backup_{timestamp}{file_path.suffix}"
        )
        shutil.copy2(file_path, backup_path)
        print(f"Backup saved: {backup_path.name}")

    # Write the new content
    with open(file_path, "w", encoding="utf-8") as file:
        file.write(content)
    print(f"File saved: {file_path.name}")

# Step 4: Define a function to read the file content
def read_file(filename: str):
    file_path = backup_dir / filename

    if not file_path.exists():
        print("File does not exist.")
        return None

    with open(file_path, "r", encoding="utf-8") as file:
        content = file.read()

    return content
def list_backups(filename: str):
    file_path = backup_dir / filename
    pattern = f"{file_path.stem}_*_backup_*{file_path.suffix}"

    backups = list(backup_dir.glob(pattern))

    if not backups:
        print("No backups found.")
        return []

    backups.sort(key=lambda f: f.stat().st_mtime, reverse=True)

    for i, backup in enumerate(backups, 1):
        print(f"{i}. {backup.name}")

    return backups


def restore_backup(filename: str, backup_index: int):
    file_path = backup_dir / filename
    backups = list_backups(filename)

    if not backups:
        return

    if backup_index < 1 or backup_index > len(backups):
        print("Invalid backup selection.")
        return

    shutil.copy2(backups[backup_index - 1], file_path)
    print("Backup restored.")
# Step 5: Run demonstration
print("=== File Operations Demo ===")

print("\n1. Creating new file:")
write_with_backup("demo.txt", "Initial content")

print("\n2. Updating file (with backup):")
write_with_backup("demo.txt", "Updated content")

print("\n3. Reading file:")
content = read_file("demo.txt")
if content is not None:
    print(content)

print("\n4. Listing backups:")
list_backups("demo.txt")

print("\n5. Restoring latest backup:")
restore_backup("demo.txt", 1)
# Step 1: Import required modules
from pathlib import Path
from datetime import datetime
import shutil

# Step 2: Define your custom working directory in Documents
SURNAME = "Tolentino"
backup_dir = Path.home() / "Documents" / f"{SURNAME}_Activity_5"
backup_dir.mkdir(exist_ok=True)

# Step 3: Define the menu-driven file manager
def file_manager():
    file_name = input("Enter filename (e.g., notes.txt): ")
    file_path = backup_dir / file_name

    while True:
        print("\n--- MENU ---")
        print("1. Write to file")
        print("2. Append to file")
        print("3. Read file")
        print("4. Backup file")
        print("5. List backups")
        print("6. Exit")

        choice = input("Choose an option (1-6): ")

        if choice == "1":
            content = input("Enter content to write:\n")
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(content)
            print("File written successfully.")

        elif choice == "2":
            more = input("Enter content to append:\n")
            with open(file_path, "a", encoding="utf-8") as f:
                f.write("\n" + more)
            print("Content appended.")

        elif choice == "3":
            if file_path.exists():
                with open(file_path, "r", encoding="utf-8") as f:
                    print("\nFile Content:\n", f.read())
            else:
                print("File not found.")

        elif choice == "4":
            if file_path.exists():
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                backup_file = file_path.with_name(
                    f"{file_path.stem}_{SURNAME}_backup_{timestamp}{file_path.suffix}"
                )
                shutil.copy2(file_path, backup_file)
                print(f"Backup created: {backup_file.name}")
            else:
                print("Cannot backup. File does not exist.")

        elif choice == "5":
            pattern = f"{file_path.stem}_*_backup_*{file_path.suffix}"
            backups = list(backup_dir.glob(pattern))

            if not backups:
                print("No backups found.")
            else:
                print("\nBackup files:")
                for backup in backups:
                    print("-", backup.name)

        elif choice == "6":
            print("Exiting the file manager.")
            break

        else:
            print("Invalid choice. Please try again.")

# Step 4: Run the menu-driven tool
if __name__ == "__main__":
    file_manager()

from pathlib import Path
import csv

student_id = "2025-XXXX"
folder = Path.home() / "Documents" / "Activity_5_Files"

files = list(folder.glob("*.txt"))

results = []

for file in files:
    text = file.read_text()
    lines = [l for l in text.splitlines() if l.strip() != ""]
    
    line_count = len(lines)
    words = text.split()
    word_count = len(words)
    char_count = len(text.replace(" ", ""))

    words_per_line = word_count / line_count if line_count else 0
    chars_per_word = char_count / word_count if word_count else 0

    results.append([file.name, line_count, word_count, char_count,
                    round(words_per_line,2), round(chars_per_word,2)])

# Sort by word density
results.sort(key=lambda x: x[4], reverse=True)

# Display
print("Filename | Lines | Words | Characters | Words/Line | Chars/Word")
for r in results:
    print(r)

# Export CSV
csv_path = folder / "content_summary.csv"
with open(csv_path, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Filename","Lines","Words","Characters","Words/Line","Chars/Word"])
    writer.writerows(results)

print("\nSummary saved to:", csv_path)

from pathlib import Path
import csv
import string

student_id = "2025-XXXX"
folder = Path.home() / "Documents" / "Activity_5_Files"

files = list(folder.glob("*.txt"))

# Load stopwords (optional)
stopwords_file = folder / "stopwords.txt"
stopwords = set()

if stopwords_file.exists():
    stopwords = set(stopwords_file.read_text().split())

word_freq = {}

for file in files:
    text = file.read_text().lower()

    # remove punctuation
    for p in string.punctuation:
        text = text.replace(p, "")

    words = text.split()

    for word in words:
        if word not in stopwords:
            word_freq[word] = word_freq.get(word, 0) + 1

# Sort
sorted_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)

# Display top words
print("Most Frequent Words:")
for word, count in sorted_words[:10]:
    print(word, ":", count)

# Export CSV
csv_path = folder / f"word_frequency_{student_id}.csv"
with open(csv_path, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Word","Count"])
    writer.writerows(sorted_words)

print("\nSaved to:", csv_path)

from pathlib import Path
from datetime import datetime
import shutil

student_id = "2025-XXXX"
student_name = "Your Full Name"

base_folder = Path.home() / "Documents" / "Activity_5_Files"
backup_dir = base_folder / f"backup_{student_id}"
backup_dir.mkdir(exist_ok=True)

file_to_backup = base_folder / f"intro_{student_id}.txt"

if file_to_backup.exists():
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    backup_name = f"{file_to_backup.stem}_{student_id}_{timestamp}.txt"
    backup_path = backup_dir / backup_name

    shutil.copy2(file_to_backup, backup_path)

    log_file = backup_dir / f"backup_log_{student_id}.txt"

    with open(log_file, "a") as log:
        log.write(f"Student: {student_name} ({student_id})\n")
        log.write(f"Original: {file_to_backup.name}\n")
        log.write(f"Backup: {backup_name}\n")
        log.write(f"Time: {timestamp}\n")
        log.write(f"Size: {file_to_backup.stat().st_size} bytes\n\n")

    print(f"Backup completed for {student_id} ({student_name})")
    print(f"File saved as: {backup_name}")
    print(f"Log updated at: {backup_dir}")
else:
    print("File not found.")