import os
import json
import csv

inputfile="rawdata.csv"
outputfile="convertedData.json"

def loadcsvData(filename):
    if not os.path.exists(filename):
        print("csv file not found")
        return[]
    with open(filename,"r",encoding="utf-8")as f:
        reader=csv.DictReader(f)
        data=list(reader)
        print(data)
        return data
def saveAsJson(data,filename):
    with open(filename,"w",encoding="utf-8")as f:
        json.dump(data,f,indent=2)
    print(f"converted {len(data)} records to {filename}")

def previewData(data,count=3):
    for row in data[:count]:
        print(json.dumps(row,indent=2))
    print("......")

def main():
        data=loadcsvData(inputfile)
        if not data:
             return
        saveAsJson(data,outputfile)
        previewData(data)

if __name__=="__main__":
     main()