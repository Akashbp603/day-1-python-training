#python list,dictionaries and functions

employees=[
    {"empid":101, "name": "john", "salary":10000},
    {"empid":102, "name": "jane", "salary":20000},
    {"empid":103, "name": "doe", "salary":30000}
]

#function 1 of displaying employee details

def display_employee():
    for emp in employees:
        print(emp)

 #function 2 of displaying employee details by id

def display_employee_by_id(empid):
    for emp in employees:
        if emp["empid"] == empid:
            return emp
    return f"employee with ID {empid} not found"
            
   

    #function 3 of caluclate their total salary 
def total_salary():
    total =0
    for emp in employees:
        total += emp["salary"]
    return total

# Sample testing of the functions
print("employee details:")
display_employee()

print("employee details by ID:")
print(display_employee_by_id(999))

print("total salary:")
print(total_salary())
