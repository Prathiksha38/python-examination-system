class Question:
    def __init__(self, qn, opt1, opt2, opt3, opt4, ans):
        self.qn = qn
        self.opt1 = opt1
        self.opt2 = opt2
        self.opt3 = opt3
        self.opt4 = opt4
        self.ans = ans


class Student:
    def __init__(self, name, password, sid):
        self.name = name
        self.password = password
        self.sid = sid


class Result:
    def __init__(self, sid, mark):
        self.sid = sid
        self.mark = mark


class Data:
    questions = []
    answers = []
    students = []
    results = []
    attended = []


data = Data()

print("===== Examination System =====")

student_id = 1001

while True:
    print("\n1. Staff Login\n2. Student Login\n3. Exit")
    choice = int(input("Enter your choice: "))

    # STAFF LOGIN
    if choice == 1:
        staff_id = int(input("Enter staff id: "))
        staff_pass = int(input("Enter staff password: "))

        if staff_id == 123 and staff_pass == 345:
            while True:
                print("\n1. View Students\n2. Create Examination\n3. Evaluation\n4. Exit")
                staff_choice = int(input("Enter choice: "))

                if staff_choice == 1:
                    print("Students attended exam:", len(data.attended))
                    for i in data.attended:
                        print("Student ID:", i)

                elif staff_choice == 2:
                    q = int(input("How many questions?: "))
                    for i in range(q):
                        qn = input("Enter Question: ")
                        opt1 = input("Option A: ")
                        opt2 = input("Option B: ")
                        opt3 = input("Option C: ")
                        opt4 = input("Option D: ")
                        ans = input("Correct Answer: ")

                        question = Question(qn, opt1, opt2, opt3, opt4, ans)
                        data.questions.append(question)

                elif staff_choice == 3:
                    sid = input("Enter student id for evaluation: ")
                    mark = 0
                    index = 0

                    for i in range(len(data.answers)):
                        if sid == data.answers[i][0]:
                            for j in range(1, len(data.answers[i])):
                                if data.questions[index].ans == data.answers[i][j]:
                                    mark += 1
                                index += 1

                    result = Result(sid, mark)
                    data.results.append(result)

                elif staff_choice == 4:
                    break

    # STUDENT LOGIN
    elif choice == 2:
        while True:
            print("\n1. Sign Up\n2. Sign In\n3. Exit")
            student_choice = int(input("Enter choice: "))

            if student_choice == 1:
                name = input("Enter name: ")
                password = int(input("Enter password: "))
                confirm = int(input("Confirm password: "))

                if password == confirm:
                    print("Registration successful")
                    print("Your ID:", student_id)

                    student = Student(name, password, student_id)
                    data.students.append(student)

                    student_id += 1
                else:
                    print("Password mismatch")

            elif student_choice == 2:
                name = input("Enter name: ")
                password = int(input("Enter password: "))

                for s in data.students:
                    if s.password == password:
                        print("Login Successful")

                        while True:
                            print("\n1. Attend Exam\n2. Result\n3. Exit")
                            exam_choice = int(input("Enter choice: "))

                            if exam_choice == 1:
                                sid = input("Enter your ID: ")

                                if sid not in data.attended:
                                    answers = []
                                    answers.append(sid)
                                    data.attended.append(sid)

                                    for q in data.questions:
                                        print("\n", q.qn)
                                        print("A)", q.opt1)
                                        print("B)", q.opt2)
                                        print("C)", q.opt3)
                                        print("D)", q.opt4)

                                        ans = input("Enter your answer: ")
                                        answers.append(ans)

                                    data.answers.append(answers)

                                else:
                                    print("You already attended the exam")

                            elif exam_choice == 2:
                                sid = input("Enter your ID: ")

                                for r in data.results:
                                    if r.sid == sid:
                                        print("\nScore:", r.mark)

                            elif exam_choice == 3:
                                break

            elif student_choice == 3:
                break

    elif choice == 3:
        print("Exiting system...")
        break
