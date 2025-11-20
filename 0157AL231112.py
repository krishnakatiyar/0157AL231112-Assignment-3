import random
import os
from datetime import datetime

students_file = "students.txt"
scores_file = "scores.txt"

students = {}
logged_user = ''
logged = False


def load_students():
    global students
    if os.path.exists(students_file):
        with open(students_file,"r") as f:
            for line in f:
                data = line.strip().split("|")
                if len(data)==7:
                    students[data[0]] = {
                        "password":data[1],
                        "name":data[2],
                        "email":data[3],
                        "contact":data[4],
                        "branch":data[5],
                        "year":data[6]
                    }

def save_students():
    with open(students_file,"w") as f:
        for user,info in students.items():
            f.write(f"{user}|{info['password']}|{info['name']}|{info['email']}|{info['contact']}|{info['branch']}|{info['year']}\n")


def register():
    print("\n--- Registration ---")
    username = input("Enter username: ")
    if username in students:
        print("Username already exists!\n")
        return
    password = input("Enter password: ")
    name = input("Enter full name: ")
    email = input("Enter email: ")
    contact = input("Enter contact no: ")
    branch = input("Enter branch: ")
    year = input("Enter year: ")

    students[username] = {
        "password":password,
        "name":name,
        "email":email,
        "contact":contact,
        "branch":branch,
        "year":year
    }
    save_students()
    print("Registration done successfully!\n")

def login():
    global logged_user, logged
    print("\n--- Login ---")
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username=="admin" and password=="admin123":
        print("Admin logged in successfully!\n")
        admin_menu()
        return

    if username in students and students[username]["password"]==password:
        logged=True
        logged_user=username
        print(f"Welcome {students[username]['name']}!\n")
        quiz_menu()
    else:
        print("Invalid username or password!\n")


def show_profile():
    print("\n--- Profile ---")
    info = students[logged_user]
    for k,v in info.items():
        if k!="password":
            print(f"{k.capitalize()}: {v}")
    print()

def update_profile():
    print("\n--- Update Profile ---")
    print("Fields: name, email, contact, branch, year")
    field = input("Enter field to update: ").lower()
    if field in students[logged_user] and field!="password":
        new_val = input("Enter new value: ")
        students[logged_user][field] = new_val
        save_students()
        print("Profile updated!\n")
    else:
        print("Invalid field!\n")


def attempt_quiz():
    questions = {
        "DSA":[
            ["What is time complexity of binary search?",["A. O(n)","B. O(log n)","C. O(n log n)","D. O(1)"],"B"],
            ["Which data structure uses FIFO?",["A. Stack","B. Queue","C. Tree","D. Graph"],"B"],
            ["Which sorting is fastest?",["A. Bubble","B. Merge","C. Quick","D. Selection"],"C"],
            ["Stack works on?",["A. LIFO","B. FIFO","C. Both","D. None"],"A"],
            ["Linked list is?",["A. Linear","B. Non Linear","C. Both","D. None"],"A"]
        ],
        "DBMS":[
            ["Which language used for query?",["A. DDL","B. DML","C. DCL","D. TCL"],"B"],
            ["Primary key is?",["A. Unique","B. Duplicate","C. None","D. Optional"],"A"],
            ["Full form of DBMS?",["A. Data Basic MS","B. Database Management System","C. Data Bank","D. None"],"B"]
        ],
        "PYTHON":[
            ["What is output of print(type([]))?",["A. list","B. tuple","C. dict","D. set"],"A"],
            ["Which keyword used for function?",["A. func","B. def","C. function","D. lambda"],"B"],
            ["Which symbol used for comments?",["A. //","B. /*","C. #","D. ;"],"C"]
        ]
    }

    print("\nCategories: DSA, DBMS, PYTHON")
    cat = input("Select category: ").upper()

    if cat not in questions:
        print("Invalid category!\n")
        return

    ques = random.sample(questions[cat], min(5,len(questions[cat])))
    score = 0

    for i,q in enumerate(ques,1):
        print(f"\nQ{i}. {q[0]}")
        for opt in q[1]:
            print(opt)
        ans = input("Enter answer (A/B/C/D): ").upper()
        if ans == q[2]:
            score += 1

    print(f"\nYour Score: {score}/{len(ques)}")
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(scores_file,"a") as f:
        f.write(f"{logged_user}\t{cat}\t{score}/{len(ques)}\t{now}\n")
    print("Score saved!\n")


def quiz_menu():
    global logged, logged_user
    while logged:
        print('''\n--- QUIZ MENU ---
1. Attempt Quiz
2. Profile
3. Update Profile
4. Logout
''')
        ch = input("Enter choice: ")
        if ch=='1':
            attempt_quiz()
        elif ch=='2':
            show_profile()
        elif ch=='3':
            update_profile()
        elif ch=='4':
            print("Logged out!\n")
            logged=False
            logged_user=''
        else:
            print("Invalid choice!\n")

def admin_menu():
    while True:
        print('''\n--- ADMIN MENU ---
1. View All Scores
2. Back
''')
        ch = input("Enter choice: ")
        if ch=='1':
            if os.path.exists(scores_file):
                with open(scores_file,"r") as f:
                    print("\n--- Scores ---")
                    print(f.read())
            else:
                print("No scores yet!\n")
        elif ch=='2':
            break
        else:
            print("Invalid choice!\n")



def main():
    load_students()
    while True:
        print('''\n===== LNCT QUIZ SYSTEM =====
1. Register
2. Login
3. Exit
''')
        ch = input("Enter choice: ")
        if ch=='1':
            register()
        elif ch=='2':
            login()
        elif ch=='3':
            print("Exiting program...")
            break
        else:
            print("Invalid choice!\n")

main()