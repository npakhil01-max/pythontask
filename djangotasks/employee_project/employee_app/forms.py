# employee_app/forms.py
from django import forms
from .models import Employee

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ['name', 'email', 'photo']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Full name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email'}),
        }

    def clean_photo(self):
        photo = self.cleaned_data.get('photo')
        if photo:
            max_size = 5 * 1024 * 1024
            if photo.size > max_size:
                raise forms.ValidationError("Image size cannot exceed 5 MB.")
        return photo
