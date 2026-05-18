name= input("Enter student's name: ")
backend= int(input("Enter Backend marks: "))
frontend=int(input("Enter Frontend marks: "))
design=int(input("Enter Design marks: "))

def calculate_average(backend,frontend,design):
    average=(backend+frontend+design)//3
    return average

def get_grade(average):
    if average>=80:
        return "A"
    elif average>=70:
        return "B"
    elif average>=60:
        return "C"
    elif average>=50:
        return "D"
    else:
        return "E"

def student_report(name,backend,frontend,design):
    average=calculate_average(backend,frontend,design)
    grade=get_grade(average)
  
    student_report_dict={
        "name": name,
        "backend": backend,
        "frontend": frontend,
        "design": design,
        "average": average,
        "grade": grade
} 
    print(student_report_dict)
    return student_report_dict
student_report(name, backend, frontend, design)

