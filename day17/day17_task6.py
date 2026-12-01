text = "Python\tGit\tPandas.\n      \n      \nPython    язык    программирования."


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

result = "\n".join(clean_lines)
print(text)        
print(clean_lines)
print(result)