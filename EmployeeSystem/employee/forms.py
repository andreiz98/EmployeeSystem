import datetime

from django import forms

from employee.models import Employee


class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = '__all__'

        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'First Name'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Last Name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email'}),
            'age': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Age'}),
            'salary': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Salary'}),
            'hire_date': forms.DateInput(attrs={'class': 'form-control','type':'date'}),
            'gender': forms.Select(attrs={'class': 'form-select'}),
            'manager': forms.Select(attrs={'class': 'form-select'}),
        }

    def clean(self):
        cleaned_data = self.cleaned_data

        get_email = cleaned_data.get('email')
        check_emails = Employee.objects.filter(email=get_email)
        if check_emails.exists():
            msg = f'Email {get_email} already exists.'
            self.add_error('email', msg)

        get_first_name = cleaned_data.get('first_name')
        get_last_name = cleaned_data.get('last_name')
        check_name = Employee.objects.filter(first_name=get_first_name, last_name=get_last_name)

        if check_name.exists():
            self.add_error('first_name', f'First Name already exists.')
            self.add_error('last_name', f'Last Name already exists.')

        get_age = cleaned_data.get('age')
        if int(get_age) < 18:
            self.add_error('age', f'Age {get_age} should be greater than or equal to 18.')


        get_hire_date = cleaned_data.get('hire_date')
        if get_hire_date >= datetime.datetime.now().date():
            self.add_error('hire_date', f'Hire Date {get_hire_date} should be in the past or now')

        return cleaned_data

class EmployeeUpdateForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ['email', 'age', 'hire_date', 'manager']

        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'First Name'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Last Name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email'}),
            'age': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Age'}),
            'salary': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Salary'}),
            'hire_date': forms.DateInput(attrs={'class': 'form-control','type':'date'}),
            'gender': forms.Select(attrs={'class': 'form-select'}),
            'manager': forms.Select(attrs={'class': 'form-select'}),
        }