text = (
    "Python\tGit\tPandas.\n      \n      \nPython    язык    программирования.\n     \n"
    "\n     Python    язык    программирования."
)


def clean_line(line):
    line = line.replace("\t", " ")
    line = " ".join(line.split())
    return line

lines = text.splitlines()
clean_lines = []

for line in lines:
    line = clean_line(line)
    if line != "":
        clean_lines.append(line)

unique_lines = []

for line in clean_lines:
    if line not in unique_lines:
        unique_lines.append(line)

result = "\n".join(unique_lines)

print(text)        
print(clean_lines)
print(unique_lines)
print(result)
print(result.lower())