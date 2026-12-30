#!/usr/bin/python3
def uppercase(str):
    result = ""
    for i in str:
        if ord(i) > 96:
            result += chr(ord(i) - 32)
            continue
        result += i
    return result
