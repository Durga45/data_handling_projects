import csv



def collectStudentData():
    students={}

    while True:
        name=input("Enter the student name or 'done' to exit(): ").strip()
        if name.lower()=="done":
            break
        if name in students:
            print("student already exists")
            continue

        try:
            marks=float(input(f"enter marks for {name}: "))
            students[name]=marks
        except ValueError:
            print("please enter valid number for marks")
    return students


def displayReport(students:dict):
    if not students:
        print("No student data X")
        return
    
    marks=list(students.values())
    maxScore=max(marks)
    minScore=min(marks)
    average=sum(marks)/len(marks)

    topper=[name for name,score in students.items() if score ==maxScore]
    bottomer=[name for name,score in students.items() if score ==minScore]

    print("\n students report card")
    print("-"*50)
    print(f"total studemnts:{len(students)}")
    print(f"average marks:{average:.2f}")
    print(f"highest marks:{maxScore} by {','.join(topper)}")
    print(f"lowest marks:{maxScore} by {','.join(bottomer)}")
    print("-"*30)
    print("detailed marks ---")
    for name,score in students.items():
        print(f" - {name}: {score}")


students=collectStudentData()
displayReport(students)
