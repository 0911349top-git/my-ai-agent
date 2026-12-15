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

# Проверяем количество символов. Так можно заметить слишком короткие или пустые файлы.
for document in documents:
    print(document["source"], len(document["text"]))

# Пустой документ. убирает пробелы и переносы строк по краям.
    if document["text"].strip() == "":
        print("Пустой документ:", document["source"])
    elif len(document["text"]) < 188:
        print(f"Предупреждение: документ '{document['source']}' слишком короткий (меньше 188 символов)!")


# Функция очистки. Убирает пустые строки.
def clean_text(text):
    lines = text.splitlines()
    clean_lines = []

    for line in lines:
        line = line.strip()
        if line != "":
            clean_lines.append(line)

    return "\n".join(clean_lines)

# Применяем функцию ко всем файлам
documents = []
documents_full = []

for file_path in files:
    text = file_path.read_text(encoding="utf-8")
    text = clean_text(text)

    if text != "":
        documents.append({
            "source": file_path.name,
            "text": text
        })

# Сохраняем очищенные документы
cleaned_dir = Path(base_dir / "cleaned")
cleaned_dir.mkdir(exist_ok=True)

# Сохраняем очищенные документы в файлы
for document in documents:
    # Формируем путь к новому файлу (например, cleaned/git.txt)
    save_path = cleaned_dir / document["source"]
    
    # Записываем текст в файл
    save_path.write_text(document["text"], encoding="utf-8")
    print(f"Сохранен очищенный файл: {save_path.name}")

print("\nВсе документы очищены и сохранены в папку 'cleaned'!")

count = 0

for document in documents:  # documents уже перезаписан очищенными текстами
    count += len(document["text"])

print(f"Суммарное количество символов после очистки: {count}")

# Находим документ, у которого len(text) максимальный
longest_doc = max(documents, key=lambda d: len(d["text"]))

print(f"Самый длинный документ: {longest_doc['source']}")
print(f"Количество символов: {len(longest_doc['text'])}")

# 2. Находим среди них самый короткий
if documents:
    shortest_doc = min(documents, key=lambda d: len(d["text"]))
    
    print(f"Самый короткий непустой документ: {shortest_doc['source']}")
    print(f"Количество символов: {len(shortest_doc['text'])}")
else:
    print("Все документы пустые.")