import os, json, hashlib

TABLE_FILE = "hash_table.json"

def hash_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()

def get_files(folder):
    files = []
    for root, _, names in os.walk(folder):
        for n in names:
            files.append(os.path.abspath(os.path.join(root, n)))
    return sorted(files)

def generate_table(folder):
    table = []
    for fp in get_files(folder):
        if os.path.basename(fp) == TABLE_FILE:
            continue
        table.append({"filepath": fp, "hash": hash_file(fp)})
    with open(TABLE_FILE, "w", encoding="utf-8") as f:
        json.dump(table, f, indent=2)
    print("Hash table generated.")

def verify_table(folder):
    if not os.path.exists(TABLE_FILE):
        print("No hash_table.json found. Run option 1 first.")
        return

    with open(TABLE_FILE, "r", encoding="utf-8") as f:
        saved_list = json.load(f)

    saved = {item["filepath"]: item["hash"] for item in saved_list}
    current_files = [fp for fp in get_files(folder) if os.path.basename(fp) != TABLE_FILE]
    current = {fp: hash_file(fp) for fp in current_files}

    for fp in sorted(set(saved) & set(current)):
        print(fp, "VALID" if current[fp] == saved[fp] else "INVALID")

    for fp in sorted(set(current) - set(saved)):
        print(fp, "NEW FILE")

    for fp in sorted(set(saved) - set(current)):
        print(fp, "DELETED")

def main():
    print("1) Generate new hash table")
    print("2) Verify hashes")
    choice = input("Choose: ").strip()
    folder = input("Directory path: ").strip().strip('"')

    if choice == "1":
        generate_table(folder)
    elif choice == "2":
        verify_table(folder)
    else:
        print("Invalid choice.")

main()