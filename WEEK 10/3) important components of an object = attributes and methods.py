class Student() :
    count = 0 #CLASS
    def __init__(self,roll_no,name,total):
        self.roll_no = roll_no #ATTRIBUTES
        self.name = name #ATTRIBUTES
        self.total = total
    def display(self):
        print(self.roll_no, self.name,self.total)

    def result(self):
        if self.total > 120 :
            print('pass')
        else:
            print('Fail')        

s0 = Student(0, 'Bhuvanesh',100)
Student.count += 1
s0.display()
s0.result()

s1 = Student(1, 'Harish',150)
Student.count += 1
s1.display()
s1.result()

print(Student.count)

'==================='
'ques => output comes class.why?'
i = int()
print(type(i))
s = str()
print(type(s))
l = list()
print(type(l))
d = dict()
print(type(d))