from pathlib import Path

chunks_dir = Path("chunks")
files = list(chunks_dir.glob("*.txt"))

chunks = []

for file_path in files:
    text = file_path.read_text(encoding="utf-8")
    chunks.append({
        "source": file_path.name,
        "text": text
    })

print(chunks[:2])
print("Загружено:", len(chunks))