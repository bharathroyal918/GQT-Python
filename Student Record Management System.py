#  Create a student record system using a dictionary where you can add, update, and 
# display student details. Use functions for each operation. 

d={}
choices='''
    1. Add Student record
    2. View Students
    3. Search Student Records
    4. Update student detalis
    5. Delete Student Details
'''
print(choices)

def addstudents():
    n=int(input("Enter no.of students :"))
    for i in range(n):
        name=input("Enter student name :")
        value=int(input("Enter Student marks :"))
        d[name]=value
    print("Students record added successfully...")
                
# addstudents()

def viewstudents():
    if len(d)==0:
        print("No student details found...")
    else:
        for name,marks in d.items():
            print("Student name :",name)
            print("Student marks :",marks)
            # print(d) 
            
# viewstudents()
        
def searchstudents():
    name=input("Enter the student name :")
    if name in d:
        print("marks:",d[name])
    else:
        print("student is not found")
# searchstudents()

def updatestudents():
    name=input("Enter the students name :")
    if name in d:
        marks = int(input("Enter the student marks :"))
        d[name]=marks
    else:
        print("Student detailsis not found...")
    print("Student marks updated successfully...")

# updatestudents()

def deletestudents():
    name=input("Enter the name to delete :")
    if name in d:
        d.pop(name)
        print("Student deleted successfully...")
    else:
        print("student not found...")
# deletestudents()

while True:
    choice=int(input("Enter the choice.. :"))
    if choice == 1:
        addstudents()
    elif choice==2:
        viewstudents()
    elif choice==3:
        searchstudents()
    elif choice == 4:
        updatestudents()
    elif choice == 5:
        deletestudents()
    else:
        inp = input("Do you want to continue..yes/no :")
        if inp.lower() == 'yes':
            continue
        else:
            print("Thank you for using my application...visit again...")
        break
        
    