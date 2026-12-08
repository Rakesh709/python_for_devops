import psutil

# print(psutil.cpu_times())
# print(dir(psutil))
# print(psutil.cpu_percent())
#print(psutil.subprocess.__doc__)  # doc will be there


# for i in range(5):
#     print(psutil.cpu_percent(interval=1))


# as a devops enf check the cpu usage for 5 sec taje a threshold from the user chekc the cpu is healty

threshold = float(input("Enter the Treshold: "))

for i in range(5):
    if psutil.cpu_percent(interval=1) > threshold:
        print("CPU is healthy")