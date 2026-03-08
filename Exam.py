class log:
    def __init__(self,qn,opt1,opt2,opt3,opt4,ans):
        self.qn=qn;
        self.opt1=opt1
        self.opt2=opt2
        self.opt3=opt3
        self.opt4=opt4
        self.ans=ans
class stud:
    def __init__(self,name,password,id):
        self.name=name
        self.password=password
        self.id=id
class res:
    def __init__(self,i,mark):
        self.i=i
        self.mark=mark
class prathi:
    v=[];l=[];st=[];u=[];kp=[]
b=prathi()


print("Examination System......!!!!")
m=[];id=1001;
while(True):
    print("1.Staff Login\t\t2.Student Login\t\t3.Exit")
    n=int(input("Enter your choice:"))
    if n==1:
        staffid=int(input("Enter your staff id: "))
        staffpassword=int(input("Enter your staff password: "))
        if staffid==123 and staffpassword==345:
            while(True):
                    print("1.view students\t2.create Examinations\t3.Evaluation\t4.Exit")
                    s=int(input("Enter your choice:"))
                    if s==1:
                        print("No of student attended the exam:",len(b.kp))
                        if(len(b.kp)>0):
                            for i in range(len(b.kp)):
                                print("ID:",*b.kp[i])
                        else:
                            print("No one is attended the exam...") 
                    elif s==2:
                        q=int(input("How many qns?"))
                        for i in range(q):
                            qn=input("Enter the question:")
                            opt1=input("1st option:")
                            opt2=input("2nd option:")
                            opt3=input("3rd option:")
                            opt4=input("4th option:")
                            ans=input("Answer is:")
                            a=log(qn,opt1,opt2,opt3,opt4,ans)
                            b.v.append(a);
                        # print(len(b.v))
                    elif s==3:
                        print("No of student attended the exam:",len(b.kp))
                        if(len(b.kp)>0):
                            id2=input("Enter your id:")
                            mark=0;x=len(b.l)
                            # print(b.l);
                            jj=0
                            for i in range(len(b.l)):
                                if id2==b.l[i][0]:
                                    for j in range(1,len(b.l[0])):
                                        if b.v[jj].ans==b.l[i][j]:
                                                mark+=1
                                        jj+=1
                            d=res(id2,mark)   
                            b.u.append(d)
                            # for i in range(len(b.u)):
                            #     print(b.u[i].mark)
                        else:
                            print("No one attended the exam...")
                    elif s==4:
                        break
    elif n==2:
        while(True):
            print("1.sign up\t2.sign in\t3.Exit")
            y=int(input("Enter your choice:"))
            if y==1:
                name=input("Enter your name:")
                password=int(input("Enter your password:"))
                confirm=int(input("Enter your confirm password:"))
                if password==confirm:
                    print("Registration Successful.....")
                    print("Your Id:",id);id+=1
                    j=stud(name,password,id)
                    b.st.append(j)
                else:
                    print("Please Enter correct password....")
            elif y==2:
                nam=input("Enter your name:")
                pas=int(input("Enter your password:"))
                for i in range(len(b.st)):
                    if b.st[i].password==pas:
                        print("Login Successfull.....")
                        while(True):
                            print("1.Attend Exam\t2.Result\t3.Exit")
                            s1=int(input("Enter your choice:"))
                            if s1==1:
                                m=[]
                                id1=input("Enter your id:")
                                if id1 not in b.kp:
                                    m.append(id1)
                                    # b.l.append(m);
                                    b.kp.append(id1)
                                    for i in range(len(b.v)):
                                        # print(len(b.v))
                                        print(b.v[i].qn)
                                        print("(A)",b.v[i].opt1)
                                        print("(B)",b.v[i].opt2)
                                        print("(C)",b.v[i].opt3)
                                        print("(D)",b.v[i].opt4)
                                        li=input("Enter your answer:")
                                        # m.append(b.v[i].qn)
                                        m.append(li)
                                    b.l.append(m);
                                else:
                                    print("you Already attended the exam")
                            elif s1==2:
                                ID=input("Enter your id:")
                                
                                for i in range(len(b.u)):
                                    # print(b.u[i].i,b.u[i].mark)
                                    if ID==b.u[i].i:
                                        if b.u[i].mark>=(q//2):
                                            print("---------------------------")
                                            print("Score:",b.u[i].mark,"PASS")
                                            print("---------------------------")
                                        else:
                                            print("---------------------------")
                                            print("Score:",b.u[i].mark,"FAIL")
                                            print("---------------------------")
                            elif s1==3:
                                break
            if y==3:
                break
    elif n==3:
        break
    





 













