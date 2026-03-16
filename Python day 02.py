machine = input("Enter the Machine name :")
temperature = int(input("Enter the temperature :"))
pressure = int(input("Enter the pressure :"))

print("Machine :",machine)
print("Temperature :",temperature)
print("Pressure :",pressure)

if temperature > 90:
    print("Critical : Machine shutdown required")
if temperature > 75:
    print("Warning : Temperature is high")
else:
    print("Temperature is normal")

if pressure >140:
    print("Warning : Pressure is high")
else:
    print("Pressure is normal")
    
