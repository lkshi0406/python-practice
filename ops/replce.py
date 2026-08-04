with open("practice.txt", "r") as f:
    data = f.read()
    data = data.replace("java", "python")
    print(data)