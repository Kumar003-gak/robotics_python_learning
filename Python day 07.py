def get_readings(count):
    temp_list = []

    for i in range(count):
        temp = int(input("Enter the temperature :"))
        temp_list.append(temp)
    return temp_list

def classify_temp(read_temp):

    critical = []
    warning = []
    normal = []

    for read in read_temp:
        if read >90:
            critical.append(read)
        elif read >80:
            warning.append(read)
        else:
            normal.append(read)
            
    return critical,warning,normal

def print_summary(temp_reading,critical,warning,normal):
    print("Temperature Reading :",temp_reading)
    print("Critical temperatures :",critical)
    print("Warning temperatures :",warning)
    print("Normal temperature :",normal)
    print("Highest temperature :",max(temp_reading))
    print("Lowest temperature :",min(temp_reading))
    if len(temp_reading)>0:
        print("Average of temperature :",sum(temp_reading)/len(temp_reading))
    else:
        print("NO readings to average")

def run_monitor():
    readings = get_readings(5)
    critical,warning,normal = classify_temp(readings)
    print_summary(readings,critical,warning,normal)

run_monitor()
    
