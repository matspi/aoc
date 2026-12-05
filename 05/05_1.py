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

    return value


for l in range(4):
    for p in product(buttons, repeat=l):
        value = 0
        for b in p:
            value = apply(value, b)
        answers.add(value)
print(answers)
print(sum(answers))
