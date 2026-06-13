import filecmp

if filecmp.cmp("Python_code_1.txt", "Python_code_2.txt"):
    print("These are the same")
else:
    print("These files are different")
