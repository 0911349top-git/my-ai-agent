from pathlib import Path

# Эта команда находит папку, в которой лежит сам скрипт (day16)
base_dir = Path(__file__).parent
# И добавляет к ней "corpus"
corpus_dir = Path(base_dir / "corpus")

print(corpus_dir)

# Поиск TXT-файлов
files = list(corpus_dir.glob("*.txt"))
print(files)

# Вывод имён файлов
for file_path in files:
    print(file_path.name)

# Читаем один файл
text = Path(corpus_dir/"python.txt").read_text(encoding="utf-8")
print(text)