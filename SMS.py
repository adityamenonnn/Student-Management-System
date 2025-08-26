import mysql.connector as con
import pyfiglet


# Helper function to get the database connection
def get_connection():
   return con.connect(host="localhost", user="root", password="kuttan2006", database="STUDENT_MANAGEMENT_SYSTEM")

# Function to create necessary tables
def create_table():
   try:
       db = get_connection()
       cursor = db.cursor()

       # Create STUDENT_DETAILS table
       cursor.execute('''
           CREATE TABLE IF NOT EXISTS STUDENT_DETAILS (
               ADMISSION_NUMBER INT PRIMARY KEY,
               NAME VARCHAR(100),
               SEX VARCHAR(10),
               CLASS INT,
               SEC VARCHAR(5),
               PHONE_NUMBER VARCHAR(15),
               EMAIL_ID VARCHAR(100),
               STREAM VARCHAR(50),
               MARKS INT,
               AVERAGE FLOAT
           )
       ''')
      
       # Create ADMIN table
       cursor.execute('''
           CREATE TABLE IF NOT EXISTS ADMIN (
               USERNAME VARCHAR(50) PRIMARY KEY,
               PASSWORD VARCHAR(50)
           )
       ''')
      
       # Insert default admin credentials if not exists
       cursor.execute("SELECT * FROM ADMIN WHERE USERNAME=%s", ('admin',))
       if not cursor.fetchone():
           cursor.execute("INSERT INTO ADMIN (USERNAME, PASSWORD) VALUES (%s, %s)", ('admin', 'admin123'))
      
       db.commit()
       cursor.close()
       db.close()
   except Exception as e:
       print(f"Error in table creation: {e}")

# Function to display all student records (Admin Only)
def show_all_students():
   try:
       db = get_connection()
       cursor = db.cursor()
       cursor.execute("SELECT * FROM STUDENT_DETAILS")
       records = cursor.fetchall()

       if records:
           for record in records:
               print(f"""
               Admission No: {record[0]}
               Name: {record[1]}
               Sex: {record[2]}
               Class: {record[3]}
               Sec: {record[4]}
               Phone No: {record[5]}
               Email ID: {record[6]}
               Stream: {record[7]}
               Marks: {record[8]}
               Average Marks: {record[9]}
               ------------------------------------
               """)
       else:
           print("No student records found.")

       cursor.close()
       db.close()
   except Exception as e:
       print(f"Error fetching student records: {e}")

# Function to search for a student (Admin and User)
def search_student():
   try:
       db = get_connection()
       cursor = db.cursor()

       choice = input("Search by (1) Admission Number (2) Name: ").strip()
       if choice == "1":
           admission_number = input("Enter Admission Number: ").strip()
           cursor.execute("SELECT * FROM STUDENT_DETAILS WHERE ADMISSION_NUMBER = %s", (admission_number,))
       elif choice == "2":
           name = input("Enter Name: ").strip()
           cursor.execute("SELECT * FROM STUDENT_DETAILS WHERE NAME LIKE %s", (f"%{name}%",))
       else:
           print("Invalid choice!")
           return

       records = cursor.fetchall()
       if records:
           for record in records:
               print(f"""
               Admission No: {record[0]}
               Name: {record[1]}
               Sex: {record[2]}
               Class: {record[3]}
               Sec: {record[4]}
               Phone No: {record[5]}
               Email ID: {record[6]}
               Stream: {record[7]}
               Marks: {record[8]}
               Average Marks: {record[9]}
               ------------------------------------
               """)
       else:
           print("No student records found.")
      
       cursor.close()
       db.close()
   except Exception as e:
       print(f"Error in search: {e}")

# Function to add a new student (Admin Only)
def add_student():
   try:
       print(".................. ADD STUDENT DETAILS ......................")
       name = input("Enter student name: ").strip()
       admission_number = int(input("Enter admission number: ").strip())
       gender = input("Enter gender: ").strip()
       student_class = int(input("Enter class: ").strip())
       section = input("Enter section: ").strip()
       phone = input("Enter phone number: ").strip()
       email = input("Enter email ID: ").strip()
       stream = input("Enter stream (Science/Commerce): ").strip().capitalize()

       if stream not in ["Science", "Commerce"]:
           print("Invalid stream.")
           return

       marks = []
       if stream == "Science":
           subjects = ["Physics", "Chemistry", "Math", "CS", "Marketing"]
       elif stream == "Commerce":
           subjects = ["Accounts", "Business Studies", "Math", "Economics", "Marketing"]

       for subject in subjects:
           marks.append(int(input(f"Enter marks for {subject}: ").strip()))

       total_marks = sum(marks)
       avg_marks = total_marks / len(marks)

       db = get_connection()
       cursor = db.cursor()
       cursor.execute('''
           INSERT INTO STUDENT_DETAILS
           (ADMISSION_NUMBER, NAME, SEX, CLASS, SEC, PHONE_NUMBER, EMAIL_ID, STREAM, MARKS, AVERAGE)
           VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
       ''', (admission_number, name, gender, student_class, section, phone, email, stream, total_marks, avg_marks))

       db.commit()
       cursor.close()
       db.close()
       print("Student added successfully.")
   except Exception as e:
       print(f"Error adding student: {e}")

# Function to delete a student (Admin Only)
def delete_student():
   try:
       admission_number = int(input("Enter admission number to delete: ").strip())

       db = get_connection()
       cursor = db.cursor()

       # Delete associated leave applications
       cursor.execute("DELETE FROM leave_applications WHERE ADMISSION_NUMBER = %s", (admission_number,))

       # Delete the student record
       cursor.execute("DELETE FROM STUDENT_DETAILS WHERE ADMISSION_NUMBER = %s", (admission_number,))

       if cursor.rowcount:
           print(f"Student with Admission Number {admission_number} deleted successfully.")
       else:
           print(f"Student with Admission Number {admission_number} not found.")

       db.commit()
       cursor.close()
       db.close()
   except Exception as e:
       print(f"Error deleting student: {e}")
   except Exception as e:
       print(f"Error deleting student: {e}")
def apply_leave():
   try:
       db = get_connection()
       cursor = db.cursor()

       admission_number = input("Enter your admission number: ").strip()
       from_date = input("Enter the start date of leave (YYYY-MM-DD): ").strip()
       to_date = input("Enter the end date of leave (YYYY-MM-DD): ").strip()
       reason = input("Enter the reason for leave: ").strip()

       cursor.execute('''
           INSERT INTO LEAVE_APPLICATIONS (ADMISSION_NUMBER,FROM_DATE,TO_DATE,REASON)
           VALUES (%s, %s, %s, %s)
       ''', (admission_number, from_date, to_date, reason))

       db.commit()
       cursor.close()
       db.close()
       print("Leave application submitted successfully.")
   except Exception as e:
       print(f"Error applying for leave: {e}")

# Function for admin to view leave applications
def view_leave_applications():
   try:
       db = get_connection()
       cursor = db.cursor()
       cursor.execute("SELECT * FROM LEAVE_APPLICATIONS")
       records = cursor.fetchall()

       if records:
           print("Leave Applications:")
           for record in records:
               print(f"""
               Admission Number: {record[0]}
               From Date: {record[1]}
               To Date: {record[2]}
               Reason: {record[3]}
               ------------------------------------
               """)
       else:
           print("No leave applications found.")

       cursor.close()
       db.close()
   except Exception as e:
       print(f"Error viewing leave applications: {e}")


# User interface
def user():
   while True:
       print("""
       *************** USER MENU ***************
       1. Search Student Details
       2. View Total Marks
       3. View Average Marks
       4. Apply for Leave
       5. Exit
       """)
       choice = input("Enter your choice: ").strip()

       if choice == "1":
           search_student()
       elif choice == "2":
           view_total_marks()
       elif choice == "3":
           view_average_marks()
       elif choice == "4":
           apply_leave()
       elif choice == "5":
           print("Exiting user menu.")
           break
       else:
           print("Invalid choice!")

# Function to view total marks
def view_total_marks():
   try:
       db = get_connection()
       cursor = db.cursor()
       admission_number = input("Enter your admission number: ").strip()
       cursor.execute("SELECT MARKS FROM STUDENT_DETAILS WHERE ADMISSION_NUMBER = %s", (admission_number,))
       record = cursor.fetchone()

       if record:
           print(f"Total Marks: {record[0]}")
       else:
           print("Student not found.")
       cursor.close()
       db.close()
   except Exception as e:
       print(f"Error viewing total marks: {e}")
\
# Function to view average marks
def view_average_marks():
   try:
       db = get_connection()
       cursor = db.cursor()
       admission_number = input("Enter your admission number: ").strip()
       cursor.execute("SELECT AVERAGE FROM STUDENT_DETAILS WHERE ADMISSION_NUMBER = %s", (admission_number,))
       record = cursor.fetchone()

       if record:
           print(f"Average Marks: {record[0]}")
       else:
           print("Student not found.")
       cursor.close()
       db.close()
   except Exception as e:
       print(f"Error viewing average marks: {e}")

# Admin interface
def admin():
   while True:
       print("""
       *************** ADMIN MENU ***************
       1. Show All Students
       2. Add New Student
       3. Delete Student
       4. Search Student
       5. View leave applications
       6. Exit
       """)
       choice = input("Enter your choice: ").strip()

       if choice == "1":
           show_all_students()
       elif choice == "2":
           add_student()
       elif choice == "3":
           delete_student()
       elif choice == "4":
           search_student()
       elif choice == "5":
           view_leave_applications()
       elif choice == "6":
           print("Exiting admin menu.")
           break
       else:
           print("Invalid choice!")

# Main function to handle login
def main():
   create_table()

   while True:
       print("""
      
▗▄▄▖▗▄▄▄▖▗▖ ▗▖▗▄▄▄ ▗▄▄▄▖▗▖  ▗▖▗▄▄▄▖    ▗▖  ▗▖ ▗▄▖ ▗▖  ▗▖ ▗▄▖  ▗▄▄▖▗▄▄▄▖▗▖  ▗▖▗▄▄▄▖▗▖  ▗▖▗▄▄▄▖     ▗▄▄▖▗▖  ▗▖▗▄▄▖▗▄▄▄▖▗▄▄▄▖▗▖  ▗▖
▐▌     █  ▐▌ ▐▌▐▌  █▐▌   ▐▛▚▖▐▌  █      ▐▛▚▞▜▌▐▌ ▐▌▐▛▚▖▐▌▐▌ ▐▌▐▌   ▐▌   ▐▛▚▞▜▌▐▌   ▐▛▚▖▐▌  █      ▐▌    ▝▚▞▘▐▌     █  ▐▌   ▐▛▚▞▜▌
▝▀▚▖  █  ▐▌ ▐▌▐▌  █▐▛▀▀▘▐▌ ▝▜▌  █      ▐▌  ▐▌▐▛▀▜▌▐▌ ▝▜▌▐▛▀▜▌▐▌▝▜▌▐▛▀▀▘▐▌  ▐▌▐▛▀▀▘▐▌ ▝▜▌  █       ▝▀▚▖  ▐▌  ▝▀▚▖  █  ▐▛▀▀▘▐▌  ▐▌
▗▄▄▞▘  █  ▝▚▄▞▘▐▙▄▄▀▐▙▄▄▖▐▌  ▐▌  █      ▐▌  ▐▌▐▌ ▐▌▐▌  ▐▌▐▌ ▐▌▝▚▄▞▘▐▙▄▄▖▐▌  ▐▌▐▙▄▄▖▐▌  ▐▌  █      ▗▄▄▞▘  ▐▌ ▗▄▄▞▘  █  ▐▙▄▄▖▐▌  ▐▌
                                                                                     
       *************** MAIN MENU ***************
       1. Login as Admin
       2. Login as User
       3. Exit
       """)
       choice = input("Enter your choice: ").strip()

       if choice == "1":
           username = input("Enter username: ").strip()
           password = input("Enter password: ").strip()

           db = get_connection()
           cursor = db.cursor()
           cursor.execute("SELECT * FROM ADMIN WHERE USERNAME = %s AND PASSWORD = %s", (username, password))
           if cursor.fetchone():
               print("Login successful!")
               admin()
           else:
               print("Invalid username or password.")
           cursor.close()
           db.close()

       elif choice == "2":
           user()
       elif choice == "3":
           print("Exiting system.")
           break
       else:
           print("Invalid choice!")

if __name__ == "__main__":
   main()
