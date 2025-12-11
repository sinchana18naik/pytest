from employee import employee_details
def test_employee_details():
    excepted_output = (
        "employee name : sinchana \n"
        "employee id : 01fe24bca169 \n"
        "department : bca\n"
        "salary : 55000"
    )
assert employee_details("sinchana","01fe24bca169","bca",55000) == excepted_output
