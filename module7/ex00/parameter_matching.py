#!/usr/bin/env python
import sys

if len(sys.argv) != 2:
    print("none")
else:
    entered = input("What was the parameter? ")
    if entered == sys.argv[1]:
        print("Good job!")
    else:
        print("Nope, sorry...")