arm = {"joint_1" :{"angle":90,"max_angle":180,"min_angle":0,"speed":20},
        "joint_2" :{"angle":-1,"max_angle":180,"min_angle":0,"speed":30},
        "joint_3" :{"angle":80,"max_angle":180,"min_angle":0,"speed":45},
        "joint_4" :{"angle":75,"max_angle":180,"min_angle":0,"speed":30},
        "joint_5" :{"angle":45,"max_angle":180,"min_angle":0,"speed":20},
        "joint_6" :{"angle":190,"max_angle":180,"min_angle":0,"speed":25}}

def arm_summary(arm_data):
    for joint,data in arm_data.items():
        print(joint)
        print("Angle:",data["angle"])
        print("Max :",data["max_angle"])
        print("Min :",data["min_angle"])
        print("Speed:",data["speed"])
        print("-------------")

def check_joint_limits(arm_data):
    for joint,data in arm_data.items():
        if data["angle"] > data["max_angle"]:
            print(joint,": Warning - angle too high")
        elif data["angle"] < data["min_angle"]:
            print(joint,": Warning - angle too low")
        else:
            print(joint,"OK")

def update_joint(arm_data,joint_name,new_angle):
    arm_data[joint_name]["angle"]=new_angle
    return arm_data

def run():
    arm_summary(arm)

    check_joint_limits(arm)

    print("------------------")

    update_joint(arm,"joint_1",200)
        
    check_joint_limits(arm)

run()
