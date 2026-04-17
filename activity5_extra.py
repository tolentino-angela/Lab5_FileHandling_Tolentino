from pathlib import Path

folder = Path("C:/Users/angela jayne/Desktop/TOLENTINO")
folder.mkdir(parents=True, exist_ok=True)

print("Folder path:", folder)

test_file = folder / "test.txt"
if not test_file.exists():
    test_file.write_text("Hello world\nPython is fun")

files = list(folder.glob("*.txt"))
print("Files found:", files)

for file in files:
    text = file.read_text()
    lines = text.splitlines()
    words = text.split()

    print(f"\nFile: {file.name}")
    print("Lines:", len(lines))
    print("Words:", len(words))
    print("Characters:", len(text))
