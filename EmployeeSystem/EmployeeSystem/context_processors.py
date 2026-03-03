from employee.models import Employee


def get_all_employees(request):
    employees = Employee.objects.all()
    return {'employees': employees}