#!/usr/bin/python3
import random
randomNum = random.randint(-10,10)
if randomNum > 0 :
    print("{} is positive".format(randomNum))
elif randomNum == 0:
    print("{} is zero".format(randomNum))
else:
    print("{} is negative".format(randomNum))
