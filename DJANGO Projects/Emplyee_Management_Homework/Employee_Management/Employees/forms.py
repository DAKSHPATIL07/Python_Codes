from django import forms
from .models import Department, Employee

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ["emp_name", "emp_salary", "emp_experience", "department"]
        widgets = {
            "emp_name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Employee name"}),
            "emp_salary": forms.NumberInput(attrs={"class": "form-control", "step": "0.01", "min": "0"}),
            "emp_experience": forms.NumberInput(attrs={"class": "form-control", "min": "0"}),
            "department": forms.Select(attrs={"class": "form-select"}),
        }

    def clean_emp_name(self):
        name = self.cleaned_data["emp_name"].strip()
        if not name:
            raise forms.ValidationError("Employee name cannot be blank.")
        return name


class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = ["dept_name"]
        widgets = {
            "dept_name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Department name"})
        }

    def clean_dept_name(self):
        name = self.cleaned_data["dept_name"].strip()
        if not name:
            raise forms.ValidationError("Department name cannot be blank.")
        return name
