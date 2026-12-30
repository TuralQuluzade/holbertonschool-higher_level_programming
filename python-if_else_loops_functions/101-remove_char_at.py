#!/usr/bin/python3
def remove_char_at(str, n):
    if n > len(str) or n < 0:
        raise TypeError
    slicedStr = str[:n] + str[n+1:]
    return slicedStr
print(remove_char_at("School", 3))