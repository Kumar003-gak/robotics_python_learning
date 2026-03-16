machine = input("Enter the Machine name :")
temperature = int(input("Enter the temperature :"))
pressure = int(input("Enter the pressure :"))
vibration = int(input("Enter the Vibration :"))

print("Machine :",machine)
print("Temperature :",temperature)
print("Pressure :",pressure)
print("Vibration :",vibration)

if temperature > 90 and pressure >140 and vibration >50:
    print("Critical : Machine failure")
elif temperature >90 and pressure >140:
    print("Emergency shutdown")
elif temperature > 75 or pressure > 140:
    print("Warning : Check temperature and pressure")
else:
    print("System normal")
    
