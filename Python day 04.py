print("Reading temperature")
total_temperature = 0
reading = 5
for i in range(1,reading + 1):
    temperature = int(input())
    print("reading",i,":",temperature)
    total_temperature += temperature

avg = total_temperature/reading
print("\nAverage temperature :",avg)
