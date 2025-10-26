from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = '__all__'
        widgets = {
            'first_name': forms.TextInput(attrs={'class':'form-control', 'placeholder':'First name'}),
            'last_name': forms.TextInput(attrs={'class':'form-control', 'placeholder':'Last name'}),
            'state': forms.TextInput(attrs={'class':'form-control'}),
            'city': forms.TextInput(attrs={'class':'form-control'}),
            'pin_code': forms.TextInput(attrs={'class':'form-control'}),
            'email': forms.EmailInput(attrs={'class':'form-control', 'placeholder':'name@example.com'}),
            'phone': forms.TextInput(attrs={'class':'form-control', 'placeholder':'10 digit phone'}),
        }

    def clean_phone(self):
        phone = self.cleaned_data.get('phone', '').strip()
        if not phone.isdigit():
            raise forms.ValidationError('Phone must contain digits only.')
        if len(phone) < 10:
            raise forms.ValidationError('Phone must be at least 10 digits.')
        return phone

    def clean_pin_code(self):
        pin = self.cleaned_data.get('pin_code', '').strip()
        if not pin.isdigit():
            raise forms.ValidationError('Pin Code must contain digits only.')
        return pin
