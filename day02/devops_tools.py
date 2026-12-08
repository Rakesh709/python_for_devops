from pathlib import Path

# file_path = r"C:/Users/kumar/Desktop/python_for_DevOps/day02/app.log"

file_path="C:/Users/kumar/Desktop/python_for_DevOps/day02/app.log"

# print(Path(file_path).read_text(encoding="utf-8"))

LEVELS= ("INFO","WARNING","ERROR")

def read_log(path):
    return Path(path).read_text(encoding="utf-8")

def count_log_levels(text):
    counter={
        "INFO":0,
        "ERROR":0,
        "WARNING":0
    }
    for line in text.splitlines():
        tokens = line.split() # this si cool -> ["this", "is", "cool"]
        for level in LEVELS:
            if level in tokens:
                counter[level]+=1 #counter["info"] = 3
    # print(counter)
    return counter

# path="C:/Users/kumar/Desktop/python_for_DevOps/day02/app.log"
# text= read_log(path)
# count_log_levels(text)