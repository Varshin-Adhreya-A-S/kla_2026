import general
import model
from functions import *
import json

def main():
    given=general.load_fun("Milestone1_input.json")
    result=[]
    for data in given:
        temp=milestone0(data)
        result.append(temp)

    with open("output1.json","w",encoding="utf-8") as f:
        json.dump(result,f)

main()