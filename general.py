from model import *
import json

def load_fun(path):
    with open(path,encoding="utf-8") as f:
        data=json.load(f)

    given=[]

    for i in data:
        temp=[]
        if "side" in i:
            temp.append(i["side"])
        else:
            temp.append(None)

        if "stage_error" in i:
            temp.append(i["stage_error"])
        else:
            temp.append(None)

        if "coverage_target" in i:
            temp.append(i["coverage_target"])
        else:
            temp.append(None)

        if "care_areas" in i:
            temp.append(i["care_areas"])
        else:
            temp.append(None)
        
        temp_data=Input(temp[0],temp[1],temp[2],temp[3])
        given.append(temp_data)
    return given
