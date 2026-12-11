acc = 2026
with open("input_11.txt", "r") as f:
    for stmt in f.readlines():
        stmt = stmt.strip()
        stmt = stmt.replace("acc = ", "")
        if " if " in stmt:
            stmt += " else acc"
        acc = eval(stmt, globals=globals())
        print(acc)
