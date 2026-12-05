from itertools import product

buttons = []

with open("input_05.txt", "r") as f:
    buttons = [b.strip() for b in f.readline().strip().split(" ")]

answers = set()


def apply(value: int, button):
    old_value = value
    button = button[1:-1]
    if button == "bksp":
        value = value // 10
    elif button == "oct":
        value = int(oct(value)[2:])
    elif "->" in button:
        value = int(str(value).replace(button[0], button[-1]))
    elif button.startswith("/"):
        value = value // int(button[1:])
    elif button.startswith("*"):
        value = value * int(button[1:])
    else:
        value = value * 10 + int(button)

    if value > 9999:
        return old_value

    return value


for i in range(1000):
    new = set((0,))
    for v in answers:
        for b in buttons:
            new.add(apply(v, b))

    answers = answers | new

print(sum(answers))
