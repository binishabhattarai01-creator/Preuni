with open("file.txt", "r", encoding="utf-8") as f:
    for x in f:
        print(x.strip())