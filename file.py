import pickle
fo=open("Student.dat","wb")
emp1={"stuid":12,"Name":"Aman"}
emp2={"stuid":13,"Name":"Anu"}
pickle.dump(emp1,fo)
pickle.dump(emp2,fo)
fo.close()

