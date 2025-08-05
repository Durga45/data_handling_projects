import json
import csv
import os

inputfile="apidata.json"
outputfile="converteddata.csv"

def loadjsonData(filename):
    if not os.path.exists(filename):
        print("json file not found")
        return []
    
    with open(filename,"r",encoding="utf-8")as f:
        try:
            return json.load(f)
        except:
            print("invalid json format")

def convertToCsv(data,outputfile):
    if not data:
        print("no data to convert")
        return
    
    fieldname=list(data[0].keys())

    with open(outputfile,"w",encoding="utf-8",newline='')as f:
        writer=csv.DictWriter(f,fieldnames=fieldname)
        writer.writeheader()
        for record in data:
            writer.writerow(record)
    print(f"converted {len(data)} records to {outputfile}")

def main():
    print("converting json to csv....")
    data=loadjsonData(inputfile)
    convertToCsv(data,outputfile)

if __name__=="__main__":
    main()