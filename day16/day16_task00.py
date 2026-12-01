from pathlib import Path

corpus_dir = Path("corpus")
print(corpus_dir)

# Поиск TXT-файлов
files = list(corpus_dir.glob("*.txt"))
print(files)

# Вывод имён файлов
for file_path in files:
    print(file_path.name)

# Читаем один файл
text = Path("corpus/python.txt").read_text(encoding="utf-8")
print(text)

# Читаем все документы
documents = []

for file_path in files:
    text = file_path.read_text(encoding="utf-8")
    documents.append(text)

print(len(documents)) # Каждый текст добавляется в список `documents`
print(documents[0])
# print(documents[1])
# print(documents[2])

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

# 28. Функция очистки. Убирает пустые строки.
def clean_text(text):
    lines = text.splitlines()
    clean_lines = []

    for line in lines:
        line = line.strip()
        if line != "":
            clean_lines.append(line)

    return "\n".join(clean_lines)

# 29. Применяем функцию ко всем файлам
documents = []

for file_path in files:
    text = file_path.read_text(encoding="utf-8")
    text = clean_text(text)

    if text != "":
        documents.append({
            "source": file_path.name,
            "text": text
        })

# 30. Сохраняем очищенные документы
cleaned_dir = Path("cleaned")
cleaned_dir.mkdir(exist_ok=True)

for document in documents:
    output_path = cleaned_dir / document["source"]
    output_path.write_text(document["text"], encoding="utf-8")

# 31. Сводка корпуса
print("Документов:", len(documents))

total_chars = 0
for document in documents:
    chars = len(document["text"])
    total_chars = total_chars + chars
    print(document["source"], "—", chars, "символов")

print("Всего символов:", total_chars)