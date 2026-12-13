from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["roll_no", "name", "standard", "marks"]
        widgets = {
            "roll_no": forms.NumberInput(attrs={"class": "form-control", "min": "1"}),
            "name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Student name"}),
            "standard": forms.TextInput(attrs={"class": "form-control", "placeholder": "Example: 10th"}),
            "marks": forms.NumberInput(attrs={"class": "form-control", "min": "0", "max": "100", "step": "0.01"}),
        }

    def clean_name(self):
        name = self.cleaned_data["name"].strip()
        if not name:
            raise forms.ValidationError("Student name cannot be blank.")
        return name

    def clean_standard(self):
        standard = self.cleaned_data["standard"].strip()
        if not standard:
            raise forms.ValidationError("Class / standard cannot be blank.")
        return standard
