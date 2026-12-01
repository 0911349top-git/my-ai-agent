text = "   Python   "
print(text.strip())

text = "Python\tGit\tPandas"
text = text.replace("\t", " ")
print(text)

text = "Python    язык    программирования"
words = text.split()
clean_text = " ".join(words)
print(clean_text)

