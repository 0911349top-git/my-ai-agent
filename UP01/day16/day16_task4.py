from pathlib import Path

# Эта команда находит папку, в которой лежит сам скрипт (day16)
base_dir = Path(__file__).parent
# И добавляет к ней "corpus"
corpus_dir = Path(base_dir / "corpus")

print(corpus_dir)

# Поиск TXT-файлов
files = list(corpus_dir.glob("*.txt"))
print(files)
print(len(files))