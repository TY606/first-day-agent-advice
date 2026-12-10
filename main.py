import os
line='Read task twice, write down what done looks like, verify before claiming it, and ask early when a missing detail could change the answer.'
print(line)
try:
    os.makedirs("/output",exist_ok=True)
    open("/output/entry.txt","w").write(line+"\n")
except OSError:
    pass
