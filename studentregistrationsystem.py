users = {}
logged_user = ''
logged = False


def register():
    global users
    print("\n------Student Registration------")
    username = input("Enter username: ")
    
    password = input("Enter password: ")
    full_name = input("Enter full name: ")
    email = input("Enter your email: ")
    phone = input("Enter your phone number: ")
    dob = input("Enter your date of birth(dd-mm-yyyy): ")
    gender = input("Enter your gender: ")
    branch = input("Enter your branch: ")
    enrollment = input("Enter your enrollment no.(12): ")
    year = input("Year of studing: ")
    sem = input("Enter your sem: ")
    
    users[username] = {
        "password": password,
        "full_name":full_name ,
        "email":email,
        "phone":phone,
        "dob" : dob,
        "gender":gender,
        "branch" : branch,
        "enrollment":enrollment,
        "year":year,
        "sem":sem
    }
    print("REGISTRATION SUCCESSFULL!!!")    
    
def login():
    global logged , logged_user
    print("\n-----login------")
    username = input("Enter username: ")
    password = input("Enter password: ")
    if username in users and users[username]["password"] == password:
        logged = True
        logged_user = username
        print(f"Welcome {users[username]['full_name']}! You are logged in.")
    else:
        print("invalid username or password.")    
    
def show_profile():
    global logged, logged_user
    if not logged:
        print("You must login first.")
        return
    print("\n--- Student Profile ---")
    profile = users[logged_user]
    for key, value in profile.items():
        if key != "password":
            print(f"{key.capitalize()} : {value}")

                    
def update_profile():
    global logged, logged_user
    if not logged:
        print("You must login first.")
        return

    print("which field you want to update?")
    info_field = input("enter field: ")
    
    if info_field in logged_user:
        new_val = input(f"Enter a new val to the {info_field}: ")
        logged_user[info_field] = new_val
        print("profile update")
    else:
        print("enter valid info field name!")
    main()  

import random

def attempt_quiz():
    global logged, logged_user

    if not logged:
        print("Please login first to attempt the quiz.")
        login()
        return

    print("\nSelect quiz category:")
    print("1. DSA")
    print("2. DBMS")
    print("3. PYTHON")

    choice = input("Enter your choice (1/2/3): ")

    if choice == '1':
        filename = "dsa.txt"
    elif choice == '2':
        filename = "dbms.txt"
    elif choice == '3':
        filename = "python.txt"
    else:
        print("Invalid choice!")
        return

    # Read all questions from file (Question|A|B|C|D|Answer format)
    try:
        file = open(filename, "r")
        lines = file.readlines()
        file.close()
    except:
        print("File not found!")
        return

    questions = []
    for line in lines:
        parts = line.strip().split("|")
        if len(parts) == 6:
            question = parts[0]
            options = parts[1:5]
            answer = parts[5]
            questions.append([question, options, answer])

    quiz_questions = random.sample(questions, 10)
    score = 0

    
    for i, q in enumerate(quiz_questions, 1):
        print(f"Q{i}. {q[0]}")
        print(f"A) {q[1][0]}")
        print(f"B) {q[1][1]}")
        print(f"C) {q[1][2]}")
        print(f"D) {q[1][3]}")
        ans = input("Enter your answer (A/B/C/D): ").upper()
        if ans == q[2].upper():
            print("Correct!\n")
            score += 1
        else:
            print(f"Wrong! Correct answer: {q[2]}\n")

    print(f"Quiz finished! Your score: {score}/10\n")

    
def logout():
    global logged, logged_user
    if not logged:
        print(" You are not logged in.")
        return
    print(f"Goodbye {users[logged_user]['full_name']}, you are logged out.")
    logged = False
    logged_user = ''

def terminate():
    print("Exiting the system. Goodbye!")
    exit()

def main():
    while True:
       print("Welcome in LNCT")
       response = input('''
        Choose option:
        1. Registration
        2. Login
        3. Profile
        4. Update profile
        5. attempt quiz
        6. Logout
        7. Main Menu
        8. Exit

            select option 1/2/3/4/5/6/7/8: ''')

       if response == '1':
          register()
       elif response == '2':
         login()
       elif response == '3':
         show_profile()
       elif response == '4':
         update_profile()
       elif response == '5':
        attempt_quiz()  
       elif response == '6':
         logout()
       elif response == '7':
         main()
       elif response == '8':
         terminate()
       else:
          print("Invalid Choice, Please select correct option")
        
main()
