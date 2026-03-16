machine = "CNC-03"
temperature = 50
pressure = 120

print("Machine:", machine)
print("Temperature:", temperature)
print("Pressure:", pressure)

if temperature > 75:
    print("Warning: Machine reached the high temperature")
else:
    print("Machine is operating within the normal temperature range")

if pressure > 140:
    print("Warning: Machine reached the high pressure")
else:
    print("Machine is operating within the normal pressure range")