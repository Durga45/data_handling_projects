import base64
import os

vaultFile="vault.txt"

def encode(text):
    return base64.b64encode(text.encode()).decode()

def decode(text):
    return base64.b64decode(text.encode()).decode()


def passwordStrengthChecker(password):
    length=len(password)
    hasUpper=any(c.isupper() for c in password)
    hasDigit=any(c.isdigit() for c in password)
    hasSpecial=any(c in "!@#$%&" for c in password)

    score=sum([length >=8, hasUpper,hasDigit,hasSpecial])
    return ["Weak","medium","Strong","very strong"][min(score,3)]


def addCredential():
    website=input("website: ").strip()
    username=input("Username: ").strip()
    password=input("Password: ").strip()

    strength=passwordStrengthChecker(password)

    line=f"{website} || {username} || {password}"
    encodedLine=encode(line)

    with open(vaultFile,"a",encoding="utf-8")as f:
        f.write(encodedLine + "\n")
        
    
    print("credential saved")


def viewCredentials():
    if not os.path.exists(vaultFile):
        print("file not found")
        return
    
    with open(vaultFile,"r",encoding="utf-8")as f:
        for line in f:
            decoded=decode(line.strip())
            website,usernme,password=decoded.split("||")
            hiddenPass='*'*len(password)
            print(f"{website} | {usernme} | {password}")


def main():
    while True:
        print("Credential manager")
        print("1. Add Credentail")
        print("2. view Credential")
        print("3. update password")
        print("4. exit")

        choice=input("Enter your choice").strip()

        match choice:
            case "1":addCredential()
            case "2":viewCredentials()
            case "4":break
            case _:print("invalid choice")

if __name__=="__main__":
    main()