#as a dev eng you need to check if your cpu % is gerater than 50%
# cpu is geater than 20 & less than 50 alert 

#psutil lib 

cpu = float(input("Enter the CPU: ")) # input is string 

print(cpu)

if cpu > 50:
    print("cpu is overload")
elif cpu > 20 and cpu < 50:
    print("send alert") 
else:
    print("cpu is normal")

