text = (
    "Python\tGit\tPandas.\n      \n      \nPython    язык    программирования.\n  Черновик.   \n"
    "\n     Python    язык    программирования.\n Служебная копия.\n"
    "Python популярный язык."
)

service_lines = [
    "черновик",
    "служебная копия"
]

# Универсальная функция clean_line()
def clean_line(line):
    line = line.replace("\u00a0", " ")  # Заменяет неразрывный пробел `\u00a0` на пробел
    line = line.replace("\t", " ")      # Заменяет табуляцию обычным пробелом.
    line = " ".join(line.split())       # Склеивает строку через пробел
    return line                         #

# Универсальная функция очищает строки, пропускает пустые и удаляет точные дубли.
def normalize_text(text):
    lines = text.splitlines()
    clean_lines = []

    for line in lines:
        line = clean_line(line)

        if line == "":
            continue
         # Проверяем, содержит ли строка служебные слова (игнорируя регистр)
        line_lower = line.lower()
        is_service = any(service in line_lower for service in service_lines)

        if not is_service and line not in clean_lines:
            clean_lines.append(line)

    return "\n".join(clean_lines)

result = normalize_text(text)


before = len(text)
after = len(result)

if before > 0:
    percent = (before - after) / before * 100
    
print("--- Исходный текст ---")
print(text)
print("\n--- Итоговый текст ---")
print(result)
print("---Процент сокращения---")
print("До:", before)
print("После:", after)
print("Удалено символов:", before - after)
print("Сокращение:", round(percent, 1), "%")
