from pathlib import Path
import csv  # Добавляем модуль для работы с CSV

def clean_line(line):
    line = line.replace("\u00a0", " ")
    line = line.replace("\t", " ")
    line = " ".join(line.split())
    return line

def normalize_text(text):
    lines = text.splitlines()
    clean_lines = []

    for line in lines:
        line = clean_line(line)
        if line == "":
            continue
        if line not in clean_lines:
            clean_lines.append(line)

    return "\n".join(clean_lines)

source_dir = Path("cleaned")
normalized_dir = Path("normalized")
normalized_dir.mkdir(exist_ok=True)

files = list(source_dir.glob("*.txt"))

count_text = 0
count_norm = 0
percent = 0  # Задаем значение по умолчанию на случай пустой папки

# Открываем файл для записи CSV
# encoding="utf-8-sig" — нужен, чтобы Excel правильно открыл русские буквы
# newline="" — предотвращает появление пустых строк в CSV файле
with open("report.csv", "w", newline="", encoding="utf-8-sig") as csv_file:
    writer = csv.writer(csv_file, delimiter=";") # Используем ; 
    
    # Записываем заголовки таблицы
    writer.writerow(["Имя файла", "Размер до", "Размер после", "Сокращение, %"])

    for file_path in files:
        text = file_path.read_text(encoding="utf-8")
        normalized = normalize_text(text)

        output_path = normalized_dir / file_path.name
        output_path.write_text(normalized, encoding="utf-8")

        # Считаем проценты для каждого отдельного файла
        len_before = len(text)
        len_after = len(normalized)
        
        # Защита от деления на ноль
        file_percent = 0
        if len_before > 0:
            file_percent = (len_before - len_after) / len_before * 100

        count_text += len_before
        count_norm += len_after

        print(file_path.name, len_before, "→", len_after)

        # Записываем строку с данными в CSV
        writer.writerow([file_path.name, len_before, len_after, round(file_percent, 1)])

    # Считаем общий процент и записываем итоговую строку в CSV
    if count_text > 0:
        percent = (count_text - count_norm) / count_text * 100

    writer.writerow(["ИТОГО", count_text, count_norm, round(percent, 1)])

# Выводим итоги в консоль
print("\nДо:", count_text)
print("После:", count_norm)
print("Удалено символов:", count_text - count_norm)
print("Сокращение корпуса:", round(percent, 1), "%")
print("Отчет сохранен в файл report.csv")