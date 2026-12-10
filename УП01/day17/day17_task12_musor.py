text = (
    "Python\tGit\tPandas.\n      \n      \nPython    язык    программирования.\n  Черновик.   \n"
    "\n     Python    язык    программирования.\n Служебная копия.\n"
    "Python популярный язык."
)

service_lines = [
    "черновик",
    "служебная копия"
]

def clean_line(line):
    line = line.replace("\t", " ")
    line = " ".join(line.split())
    return line

lines = text.splitlines()
clean_lines = []

# Очищаем строки и убираем пустые
for line in lines:
    line = clean_line(line)
    if line != "":
        clean_lines.append(line)

unique_lines = []

# Фильтруем служебные строки и ищем уникальные
for line in clean_lines:
    # Переводим текущую строку в нижний регистр для сравнения
    line_lower = line.lower()
    
    # Проверяем, есть ли служебное слово внутри строки
    is_service = any(service in line_lower for service in service_lines)
    
    # Если это не служебная строка И её ещё нет в списке уникальных
    if not is_service and line not in unique_lines:
        unique_lines.append(line)

result = "\n".join(unique_lines)

print("--- Исходный текст ---")
print(text)
print("\n--- Очищенные строки ---")
print(clean_lines)
print("\n--- Уникальные строки (без служебных) ---")
print(unique_lines)
print("\n--- Итоговый текст ---")
print(result)