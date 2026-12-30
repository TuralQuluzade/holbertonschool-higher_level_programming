#!/usr/bin/python3
def islower(x):
    if len(x.strip()) == 0:
        raise TypeError
    return str(x).islower()
