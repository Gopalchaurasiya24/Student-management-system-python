class Student_Management_System:
    def __init__(self,filename):
        self.filename=filename
        self.Student={}
        self.load_Student()
    def Add_Student(self):
            name=input("Enter Student Name:")
            roll_no=input("Student Roll no. :")
            marks=input("Enter Student Marks")
            self.Student[roll_no]=[name,marks]
    def Show_Student(self):
        if not self.Student:
            print("No Data has been found:")
            return
        print("\n Student record:\n")
        for i in self.Student:
            name,marks=self.Student[i]
            print("Name :",name,"\nRoll No. :",i,"\nMarks:",marks)
    def save_Student(self):
        if not self.Student:
            print("No Data to save")
            return
        file=open(self.filename,"w")
        for roll in self.Student:
            name,marks=self.Student[roll]
            file.write(name+","+roll+","+marks+"\n")
        file.close()
    def load_Student(self):
        try:
            file=open(self.filename,"r")
            for line in file:
                name,roll,marks=line.strip().split(",")
                self.Student[roll]=name,marks
        except:FileNotFoundError
        pass
    def menu(self):
            while  True:
                print("1.Add Student\n2.Show Student\n3.Save_Student")
                choice = input("Enter choice: ")
                if choice == "1":
                    self.Add_Student()
                elif choice == "2":
                    self.Show_Student()
                elif choice == "3":
                    self.save_Student()
                    print("Data saved. Exiting program.")
                    break
                else:
                    print("Invalid choice. Try again.")
data=Student_Management_System("Student.txt")
data.menu()