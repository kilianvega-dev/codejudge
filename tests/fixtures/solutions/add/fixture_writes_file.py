# Test fixture: writes into the current directory.
open("leak.txt", "w").write("x")


def add(a, b):
    return a + b
