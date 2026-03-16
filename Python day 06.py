temperature_list = []
critical_temp = []
warning_temp = []
readings = 5

for i in range(readings):
    temperature = int(input("Enter temperature reading: "))
    temperature_list.append(temperature)
    print("Reading",i,":",temperature)

    if temperature >90:
        critical_temp.append(temperature)
    elif temperature >80:
        warning_temp.append(temperature)
    else:
        print("System is normal")
        
print("All temperatures :",temperature_list)
print("Critical : reading\n",critical_temp)
print("Warning : reading\n",warning_temp)
print("Highest temperature :",max(temperature_list))
print("Lowest temperature :",min(temperature_list))

Average = sum(temperature_list)/ len(temperature_list)

print("Average temperature :",Average)

