text_1 = "Python\tGit\tPandas"
text_2 = "Python    язык    программирования"


def clean_line(line):
    line = line.replace("\t", " ")
    line = " ".join(line.split())
    return line

print(clean_line(text_1))
print(clean_line(text_2))