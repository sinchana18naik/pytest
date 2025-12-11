def employee_details(name,emp_id,department,salary):
    result = (
        f"employee name: {name}\n"
        f"employee id : {emp_id}\n"
        f"department : {department}\n"
        f"salary : {salary}\n"
    )
    return result
if __name__ == "__main__" :
    name = "sinchana"
    emp_id = "01fe24bca169"
    department = "bca"
    salary = 55000
    print(employee_details(name,emp_id,department,salary))
