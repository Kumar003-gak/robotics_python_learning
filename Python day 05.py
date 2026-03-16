high_temperature = 0
readings = 5
print("Reading the Temperature:")

for i in range(1,readings+1):
    temperature = int(input("\nEnter temperature:"))
    print("\nReading",i,":",temperature)

    if temperature > high_temperature:
        high_temperature = temperature

    if temperature >95:
        print("\nCritical: Machine shutdown")
    elif temperature > 80:
        print("\nWarning: High temperature")
    else:
        print("\nSystem is normal")

print("\nHigh temperature recorded:",high_temperature)

    

