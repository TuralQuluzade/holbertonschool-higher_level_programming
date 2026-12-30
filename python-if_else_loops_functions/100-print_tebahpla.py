#!/usr/bin/python3
is_capital = False
for i in reversed(range(97, 123)):
    if is_capital:
        print("{}".format(chr(i - 32)), end="")
        is_capital = False
        continue
    print("{}".format(chr(i)), end="")
    is_capital = True
