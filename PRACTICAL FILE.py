a=eval(input("Enter 1st list"))
b=eval(input("Enter second list"))
c=[]
for i in b:
    c.append(i)
    for j in a:
        c.append(j)
print(c)


a=int(input("Enter a number"))
if a>100000:
    a=(135/100)*a
elif 100000<=a<200000:
    a=(130*a)/100
elif 200000<=a:
    a=(120*a)/100
print(a)

a=eval(input("Enter a list"))
s=0
for i in a:
    if i%10==2:
        s+=i
print(s)


student1_marks = {"S001": {"Math": 85, "Science": 90}, "S002": {"Math": 92, "Science": 88}}
student2_marks = {"S001": {"English": 88}, "S003": {"Math": 78, "Science": 84}}
merged_marks = student1_marks.copy()
merged_marks.update(student2_marks)
print(merged_marks)


#armstrong
num=int(input("enter 3 digit number"))
sum=0
while num>0:
   a=num%10
   num=num//10
   sum=sum+(a**3)
if sum==num:
   print(num,"is an artmstrong number")
else:
   print(num,"is not an armstrong number")


n=int(input("enter a number"))
for i in range(n,0,-1):
   for j in range(i,n+1):
       print(j,end="")
   print()


#formula for sum of n number==> Sn=n/2(2a+d(n-1))
def sum_of_series(n):
   x=n * (2 + (n - 1) * 2) // 2
   print(x)
sum_of_series(10)

def prime(n):
    for i in range (2,n//2+1):
        if n%i==0:
            print(i,"is not prime")
        else:
            print(i,"is prime")
prime(6)
prime(11)


def ser(x):
    sum=0
    for i in range(1,x):
        if i%2==0:
            sum=1/(x**i)
            print(sum)
ser(3)


def ser(x):
    sum=0
    for i in range(3,x,2):
        sum=1+1/(x**i)
        print(sum)
ser(3)


def pal(x):
    l=[]
    for i in x:
        l.append(i)
    if l==l[::-1]:
        print("it is pallindrome")
    else:
        print("it is not a pallindrome")
pal("wow")
pal("123")


a=eval(input("enter a list of length 7"))
l=len(a)
print("1.Linear Search")
print("2.Max value")
print("3.min Value")
def search(a,l):
    x=eval(input("Enter element to find"))
    for i in range(0,l):
        if x==a[i]:
            print("Found at index",i)
        else:
            pass
def max(a,l):
    for i in range(0,l):
        for j in range(0, l-i-1):  
            if a[j] >a[j+1]:
                a[j], a[j+1] = a[j+1], a[j]
    print(a[-1],"is the max")
def min(a,l):
    for i in range(0,l):
        for j in range(0, l-i-1):  
            if a[j] >a[j+1]:
                a[j], a[j+1] = a[j+1], a[j]
    print(a[0],"is the min")
while True:
    ch=int(input("enter chice"))
    if ch==1:
        search(a,l)
    elif ch==2:
        max(a,l)
    elif ch==3:
        min(a,l)
    else:
        break


def fact(n):
   fact=1
   for i in range (1,n+1):
       fact=fact*i
   return(fact)
fact(5)


def cylinder_volume(radius, height,  units='cm^3'):
    import math
    vol=(1/3*math.pi*radius*radius*height,units)
    print(vol)
cylinder_volume(10,10)


with open("abc.txt","r") as f:
   with open("xyz.txt","w") as f2
   for i in f.readlines():
       if "a" or "A" not in i:
           f2.write(i)

vowels = 0
consonants = 0
lower = 0
upper = 0
fr = open(‘aditya.txt','r')
for x in fr:
    for letter in x:
        if letter.islower():
            lower += 1
            if letter in 'aieou':
                vowels += 1
            else:
                consonants += 1
        if letter.isupper():
            upper += 1
            if letter in 'aieou':
                vowels += 1
            else:
                consonants += 1
print(vowels, consonants, lower, upper)


#
import pickl
# Part 1: Writing records to the binary file
rec = []
with open("abc.bin", "wb") as f:
    x = int(input("Enter number of entries: "))
    for _ in range(x):
        rollno = int(input("Enter roll number: "))
        name = input("Enter name: ")
        marks = int(input("Enter marks: "))
        recs = [rollno, name, marks]
        rec.append(recs)
    # Store the entire list once at the end
    pickle.dump(rec, f)
# Part 2: Reading and updating records in the binary file
with open("abc.bin", "rb") as f:
    data = pickle.load(f)
    print("Current records in the file:", data)
r = int(input("Enter roll number to update: "))
found = False
# Update the specific roll number's marks
for record in data:
    if record[0] == r:  # Compare roll numbers
        new_marks = int(input("Enter new marks: "))
        record[2] = new_marks  # Update marks
        found = True
        break
if not found:
    print("Roll number not found.")
else:
    # Save updated records back to file
    with open("abc.bin", "wb") as f:
        pickle.dump(data, f)
    print("Updated records:", data)


with open("abc.txt","r") as f:
   a=f.read()
   x=a.split()
   for i in x:
       print(i,sep="#")

import pickle
record = []
roll_no = int(input("Enter rollno"))
marks = int(input("Enter marks"))
name = input("Enter name")
data = [roll_no,marks,name]
record.append(data)
f = open('student','wb')
pickle.dump(record,f)
print("record added")
f.seek(0)
f = open('student','rb')
stud = pickle.load(f)
for x in stud:
    roll_no = x[0]
    marks = x[1]
    name = x[2]
    print(roll_no,marks,name)
 
f.seek(0)
f = open('student','rb')
stud = pickle.load(f)
roll_no = int(input("Enter rollno"))
flag = False
for x in stud:
    if x[0] == roll_no:
        print(x[1])
        flag = True
if not flag:
    print("not found")
f.close()

with open("POEM.TXT","r") as f: 
	tcount=0 
	thcount=0 
	for i in f: 
    	if "to" in i: 
        	tcount+=1 
    	if "the" in i: 
        	thcount+=1 
	print("\nNo. of words that are 'To': ",tcount) 
	print("No. of words that are 'The': ",thcount


 import pickle
record = []
roll_no = int(input("Enter rollno"))
marks = int(input("Enter marks"))
name = input("Enter name")
data = [roll_no,marks,name]
record.append(data)
f = open('student','wb+')
pickle.dump(record,f)
print("record added")
 
f.seek(0)
f2 = open('student1','wb+')
stud = pickle.load(f)
roll_no = int(input("Enter rollno"))
marks = int(input("Enter marks"))
name = input("Enter name")
data = [roll_no,marks,name]
for x in stud:
    if x[0] == roll_no:
        pickle.dump(data,f2)
    else:
        pickle.dump(x,f2)
 
f2.seek(0)
f2 = open('student1','rb')
stud = pickle.load(f2)
for x in stud:
    print(x)
f2.close()


import csv
with open("abc.csv","w") as f:
   recs=[]
   x=int(input("enter number of records"))
   for i in range x:
       empno=int(input("enter emp no"))
       name=input("Enter name")
       sal=int(input("Enter salary"))
       rec=[empno,name,sal]
       recs.append(rec)
   csvw=csv.writer(f)
   csw.writelines(recs)
with open("abc.csv","r") as f:
   csvr=csv.reader(f)
   for i in csvr:
       x=int(input("Enter no to find"))
       if i[0]==x:
           print(i)
       else:
           print("Not found")


 import csv
newfile = open("csv_file2.csv",'w+',newline='')
csvwriter = csv.writer(newfile,delimiter=',')
rows = eval(input("Enter rows"))
for row in rows:
    csvwriter.writerow(row) 
newfile.seek(0) 
csvreader = csv.reader(newfile)
 empcheck = (input("Enter number: "))
flag = False
for row in csvreader:
    print(row)
    if row[1][0] == 'A':
        print('Found')
        print(row[1:])
        flag = True
if flag == False:
    print('Not found')


import csv
newfile = open("csv_file2.csv",'w+',newline='')
csvwriter = csv.writer(newfile,delimiter=',')
 rows = eval(input("Enter rows"))
 for row in rows:
    csvwriter.writerow(row)
newfile.seek(0)
csvreader = csv.reader(newfile)
flag = False
for row in csvreader:
    print(row)
    if row[1][0] == 'S' and len(row[1]) <= 20:
        print('Found')
        print(row[1:])
        flag = True
if flag == False:
    print('Not found')
 


Student=[]
l=eval(input("Enter a list"))
top=None
def push(l,item):
   l.append(item)
   top=len(l)-1
   if len(l)==0:
       return("underflow")
def pop(l):
   l.pop()
   top=len(l)-1
   if len(l)==0:
       return("Underflow")
def peek(l):
   if len(l)==0:
       return("Underflow")
   else:
       top=len(l)-1
       return(l[top])
def show(l):
   if len(l)==0:
       return("Underflow")
   else:
       top=len(l)-1
       for i in range(-1,-len(l)-1,-1):
           print(l[i],end="")


Employeedata=[]
while True:
   print('''1.Push
         2.Pop
         3.Display''')
   ch=int(input("Enter a choice"))
   if ch==1:
       item=eval(input("Enter item to append"))
       push(Employeedata,item)
   elif ch==2:
       pop(Employeedata)
   elif ch==3:
       show(Employeedata)
   else:
       print("Invalid Output")

def push(l,item):
   l.append(item)
   top=len(l)-1
   if len(l)==0:
       return("underflow")
def pop(l):
   l.pop()
   top=len(l)-1
   if len(l)==0:
       return("Underflow")
def peek(l):
   if len(l)==0:
       return("Underflow")
   else:
       top=len(l)-1
       return(l[top])
def show(l):
   if len(l)==0:
       return("Underflow")
   else:
       top=len(l)-1
       for i in range(-1,-len(l)-1,-1):
           print(l[i],end="")


BookRecord=[]
while True:
   print('''1.Push
         2.Pop
         3.Display''')
   ch=int(input("Enter a choice"))
   if ch==1:
       item=eval(input("Enter item to append"))
       push(BookRecord,item)
   elif ch==2:
       pop(BookRecord)
   elif ch==3:
       show(BookRecord)
   else:
       print("Invalid Output")

def push(l,item):
   l.append(item)
   top=len(l)-1
   if len(l)==0:
       return("underflow")
def pop(l):
   l.pop()
   top=len(l)-1
   if len(l)==0:
       return("Underflow")
def peek(l):
   if len(l)==0:
       return("Underflow")
   else:
       top=len(l)-1
       return(l[top])
def show(l):
   if len(l)==0:
       return("Underflow")
   else:
       top=len(l)-1
       for i in range(-1,-len(l)-1,-1):
           print(l[i],end="")


while True:
   print('''1. Push
2. Pop
3. Display
4. Exit''')
  
   ch = int(input(": "))
  
   if ch == 1:
       pincode = input("Enter the pincode: ")
       city = input("Enter the city name: ")
       item = {'pincode': pincode, 'city': city}
       push(Directory, item)
  
   elif ch == 2:
       pop(Directory)
  
   elif ch == 3:
       show(Directory)
  
   elif ch == 4:
       break
  
   else:
       print("Invalid.")



def PUSH(countryname):
   cname = input("Enter name of the country to be added: ")
   countryname.append(cname) 
def POP(countryname):
   if countryname != []:
       print("Empty stack of encyclopedia")
def SHOW(countryname):
   print(countryname)
STACK=[]

ch = “

while ch != 'Q':

   print("P: PUSH O: POP S: SHOW Q:QUIT")

   ch= input("Enter your choice")

   if ch == "P":

       PUSH(STACK)

   elif ch == "O":

       POP(STACK)

   elif ch == "S":

       SHOW(STACK)

   elif ch == "Q":

       break


import mysql.connector
from datetime import datetime


def connect():
    return mysql.connector.connect(host="localhost", user="root", password="root123", 
def create_table():
    db = connect()
    cursor = db.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS Student (Roll_no INT PRIMARY KEY, Name CHAR(20), Sclass VARCHAR(5), Age INT, Gender CHAR(10), Date_of_Joining DATE DEFAULT CURRENT_DATE, Percentage FLOAT)")
    db.close()
def insert(n):
    db = connect()
    cursor = db.cursor()
    for _ in range(n):
        roll_no = int(input("Enter Roll No: "))
        name = input("Enter Name: ")
        sclass = input("Enter Class: ")
        age = int(input("Enter Age: "))
        gender = input("Enter Gender: ")
        percentage = float(input("Enter Percentage: "))
        query = "INSERT INTO Student (Roll_no, Name, Sclass, Age, Gender, Percentage) VALUES (%s, %s, %s, %s, %s, %s)"
        values = (roll_no, name, sclass, age, gender, percentage)
        cursor.execute(query, values)
        db.commit()
        print("Record inserted successfully.")
    db.close()



import mysql.connector
from datetime import datetime


def connect():
    return mysql.connector.connect(host="localhost", user="root", password="root123", 
def create_table():
    db = connect()
    cursor = db.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS Student (Roll_no INT PRIMARY KEY, Name CHAR(20), Sclass VARCHAR(5), Age INT, Gender CHAR(10), Date_of_Joining DATE DEFAULT CURRENT_DATE, Percentage FLOAT)")
    db.close()
def insert(n):
    db = connect()
    cursor = db.cursor()
    for _ in range(n):
        roll_no = int(input("Enter Roll No: "))
        name = input("Enter Name: ")
        sclass = input("Enter Class: ")
        age = int(input("Enter Age: "))
        gender = input("Enter Gender: ")
        percentage = float(input("Enter Percentage: "))
        query = "INSERT INTO Student (Roll_no, Name, Sclass, Age, Gender, Percentage) VALUES (%s, %s, %s, %s, %s, %s)"
        values = (roll_no, name, sclass, age, gender, percentage)
        cursor.execute(query, values)
        db.commit()
        print("Record inserted successfully.")
    db.close()


def delete(roll_no):
    db = connect()
    cursor = db.cursor()
    query = "DELETE FROM Student WHERE Roll_no = %s"
    cursor.execute(query, (roll_no,))
    db.commit()
    print("Record deleted successfully.")
    db.close()


def fetch():
    db = connect()
    cursor = db.cursor()
    query = "SELECT * FROM Student WHERE MONTH(Date_of_Joining) = 6"
    cursor.execute(query)
    results = cursor.fetchall()
    for row in results:
        print(row)
    db.close()


def display():
    db = connect()
    cursor = db.cursor()
    query = "SELECT * FROM Student"
    cursor.execute(query)
    results = cursor.fetchall()
    for row in results:
        print(row)
    db.close()


def main():
    create_table()
    while True:
        print("Student Database Menu")
        print("1. Insert Records")
        print("2. Delete Record by Roll No")
        print("3. Fetch Records Joined in June")
        print("4. Display All Records")
        print("5. Exit")
        
        choice = int(input("Enter your choice: "))
        
        if choice == 1:
            n = int(input("Enter the number of records to insert: "))
            insert(n)
        elif choice == 2:
            roll_no = int(input("Enter Roll No to delete: "))
            delete(roll_no)
        elif choice == 3:
            print("Fetching records of students who joined in June:")
            fetch()
        elif choice == 4:
            print("Displaying all records:")
            display()
        elif choice == 5:
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()





import mysql.connector
conn = mysql.connector.connect(host="localhost", user="root", password="root1234", database="file")
cursor = conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS Employee (EmpNo INT PRIMARY KEY, Name CHAR(20), Date_of_Joining DATE DEFAULT SYSDATE(), Age INT, Address CHAR(10), Salary FLOAT DEFAULT 10000, Commission FLOAT)")
conn.commit()
def insert():
emp_no = int(input("Enter Employee Number: ")
name = input("Enter Name: ")
 age = int(input("Enter Age: "))
address = input("Enter Address: ")
salary = float(input("Enter Salary: "))
   commission = float(input("Enter Commission: "))
 cursor.execute("INSERT INTO Employee (EmpNo, Name, Age, Address, Salary, Commission) VALUES (%s, %s, %s, %s, %s, %s)", (emp_no, name, age, address, salary, commission))
conn.commit()
    print("Employee record inserted.")
def update():
    emp_no = int(input("Enter Employee Number to update address: "))
    new_address = input("Enter new Address: ")
    cursor.execute("UPDATE Employee SET Address = %s WHERE EmpNo = %s", (new_address, emp_no))
    conn.commit()
    print("Address updated.")
def show():
    cursor.execute("SELECT Name, Salary + Commission AS Total_Salary FROM Employee")
    results = cursor.fetchall()
    print("Name\tTotal Salary")
    for row in results:
        print(f"{row[0]}\t{row[1]}")
def display():
    cursor.execute("SELECT * FROM Employee")
    results = cursor.fetchall()
    print("EmpNo\tName\tDate of Joining\tAge\tAddress\tSalary\tCommission")
    for row in results:
        print(f"{row[0]}\t{row[1]}\t{row[2]}\t{row[3]}\t{row[4]}\t{row[5]}\t{row[6]}")
while True:
    print("\nMenu:")
    print("a) Insert data")
    print("b) Update address based on Emp No")
    print("c) Show name and total salary (salary + commission)")
    print("d) Display all records")
    print("e) Exit")
    choice = input("Enter your choice: ").strip().lower()
    if choice == 'a':
        insert()
    elif choice == 'b':
        update()
    elif choice == 'c':
        show()
    elif choice == 'd':
        display()
    elif choice == 'e':
        break
    else:
        print("Invalid choice. Please try again.")
cursor.close()
conn.close()



import mysql.connector
def conn():
    return mysql.connector.connect(host="localhost", user="root", password="root1234", database="file")
def insert(cursor, emp_id, name, salary, age, gender, doj, designation):
    query = "INSERT INTO Employee (Emp_id, Name, ESalary, EAge, EGender, Date_of_Joining, Designation) VALUES (%s, %s, %s, %s, %s, %s, %s)"
    data = (emp_id, name, salary, age, gender, doj, designation)
    cursor.execute(query, data)
def search(cursor):
    query = "SELECT * FROM Employee WHERE ESalary > 25000"
    cursor.execute(query)
    return cursor.fetchall()
def main():
    conn_obj = conn()
    cursor = conn_obj.cursor()
    while True:
        print("Menu:")
        print("1. Insert Employee Record")
        print("2. Search Employees with Salary above 25000")
        print("3. Exit")
        choice = int(input("Enter your choice: "))

        if choice == 1:
            emp_id = int(input("Enter Employee ID: "))
            name = input("Enter Name: ")
            salary = float(input("Enter Salary: "))
            age = int(input("Enter Age: "))
            gender = input("Enter Gender (M/F): ")
            doj = input("Enter Date of Joining (YYYY-MM-DD): ")
            designation = input("Enter Designation: ")
            insert(cursor, emp_id, name, salary, age, gender, doj, designation)
            conn_obj.commit()
            print("Record inserted successfully.")
        elif choice == 2:
            employees = search(cursor)
            for emp in employees:
                print(emp)
        elif choice == 3:
            break
        else:
            print("Invalid choice. Please try again.")
    cursor.close()
    conn_obj.close()


import mysql.connector
def conn():
return mysql.connector.connect(host="localhost", user="root", password="root1234", database="file")
def insert(cursor, emp_id, name, salary, age, gender, doj, designation):
    query = "INSERT INTO Employee (Emp_id, Name, ESalary, EAge, EGender, Date_of_Joining, Designation) VALUES (%s, %s, %s, %s, %s, %s, %s)"
    data = (emp_id, name, salary, age, gender, doj, designation)
    cursor.execute(query, data)
def search(cursor):
    query = "SELECT * FROM Employee WHERE Designation = 'Planning Engineer'"
    cursor.execute(query)
    return cursor.fetchall()
def main():
    conn_obj = conn()
    cursor = conn_obj.cursor()
    while True:
        print("Menu:")
        print("1. Insert Employee Record")
        print("2. Search Employees with Salary above 25000")
        print("3. Exit")
        choice = int(input("Enter your choice: "))
        if choice == 1:
            emp_id = int(input("Enter Employee ID: "))
            name = input("Enter Name: ")
            salary = float(input("Enter Salary: "))
            age = int(input("Enter Age: "))
            gender = input("Enter Gender (M/F): ")
            doj = input("Enter Date of Joining (YYYY-MM-DD): ")
            designation = input("Enter Designation: ")
            insert(cursor, emp_id, name, salary, age, gender, doj, designation)
            conn_obj.commit()
            print("Record inserted successfully.")
        elif choice == 2:
            employees = search(cursor)
            for emp in employees:
                print(emp)
        elif choice == 3:
            break
        else:
            print("Invalid choice. Please try again.")
    cursor.close()
    conn_obj.close()

