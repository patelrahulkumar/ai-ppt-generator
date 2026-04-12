def read_file(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    print("\n FILE CONTENT:\n")
    print(content)

    return content