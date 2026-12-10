from pathlib import Path

base_dir = Path(__file__).parent
corpus_dir = Path(base_dir / "corpus")

print(corpus_dir)

# Поиск TXT-файлов
files = list(corpus_dir.glob("*.txt"))
# print(files)

# Вывод имён файлов
for file_path in files:
    print(file_path.name)

# Храним текст и источник вместе
documents = [] # Теперь каждый элемент списка — словарь с двумя полями.

for file_path in files:
    text = file_path.read_text(encoding="utf-8")
    document = {
        "source": file_path.name,
        "text": text
    }
    documents.append(document)

print(documents[1]["source"])
# print(documents[1]["text"])

# 23. Проверяем количество символов. Так можно заметить слишком короткие или пустые файлы.
for document in documents:
    print(document["source"], len(document["text"]))

# 24. Пустой документ. убирает пробелы и переносы строк по краям.
    if document["text"].strip() == "":
        print("Пустой документ:", document["source"])
    elif len(document["text"]) < 188:
        print(f"Предупреждение: документ '{document['source']}' слишком короткий (меньше 188 символов)!")
