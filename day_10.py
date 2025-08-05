import json
import os
from cryptography.fernet import Fernet
from datetime import datetime


vaultfile="notesvault.json"

keyfile="vault.key"

def loadOrCreateKey():
    if not os.path.exists(keyfile):
        key=Fernet.generate_key()
        with open(keyfile,"wb")as f:
            f.write(key)
    else:
        with open(keyfile,"rb")as f:
            key=f.read()
    return Fernet(key)

fernet=loadOrCreateKey()

def loadVault():
    if not os.path.exists(vaultfile):
        return []
    with open(vaultfile,"r",encoding="utf-8")as f:
        return json.load(f)


def saveVault(data):
    with open(vaultfile,"w",encoding="utf-8")as f:
        json.dump(data,f,indent=2)


def addNote():
    title=input("Enter note title: ").strip()
    content=input("Enter note content: ").strip()

    encryptedContent=fernet.encrypt(content.encode()).decode()
    timestamp=datetime.now().strftime("&y=%m-%d %H:%M:%S")

    data=loadVault()
    data.append({
        "title":title,
        "content":encryptedContent,
        "timestamp":timestamp
    })

    saveVault(data)
    print("data saved")


def listnotes():
    data=loadVault()
    if not data:
        print("no notes yet")
        return
    
    for i,note in enumerate(data,1):
        print(f"{i}. {note['title']} {note['timestamp']}")


def viewNote():
    listnotes()
    try:
        index=int(input("enter note number to view:"))-1
        data=loadVault()
        if 0<=index<=len(data):
            encryptedcontent=data[index]["content"]
            decrypted=fernet.decrypt(encryptedcontent.encode()).decode()
            print(f"\n {data[index]['title']} - {data[index]['timestamp']}\n\n {decrypted}")
        else:
            print("invalid selection")
    except:
        print("invalid input")


def searchnote():
    keyword=input("enter the keyword to search: ").strip().lower()
    data=loadVault()
    found=[note for note in data if keyword in note["title"].lower()]
    if not found:
        print("no matching notes")
    else:
        for note in found:
            print(f"{note["title"]} {note["timestamp"]}")

def main():
    while True:
        print("offline notes locker")
        print("1.add notes")
        print("2. list notes")
        print("3.view note")
        print("4.search notes")
        print("5. exit")

        choice=input("enter an option:").strip()

        match choice:
            case "1":addNote()
            case "2":listnotes()
            case"3":viewNote()
            case  "5":break
            case _:print("invalid input")

if __name__=="__main__":
    main()