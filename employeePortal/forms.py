from django import forms
from employee.models import AdminDetails
from employee.models import EmployeeDetails
class AdminForm(forms.ModelForm):
    class Meta:
        model = AdminDetails
        fields = [
            'admin_name',
            'username',
            'password',
            'email'
        ]
        widgets = {
            'password': forms.PasswordInput()
        }
class EmployeeProfile_Form(forms.ModelForm):

    class Meta:
        model = EmployeeDetails

        fields = [
            'name',
            'email',
            'dob',
            'phone',
            'gender',
            'department',
            'joiningDate',
            'employmentType',
            'address',
            'city',
            'state',
            'pinCode',
            'photo',
            'emergencyContactName',
            'emergencyContactNumber',
            'relationship',
            'accountHolderName',
            'bankName',
            'accountNumber',
            'ifscCode',
            'branchName',
            'accountType',
        ]

        widgets = {
            'dob': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),

            'joiningDate': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),

            'gender': forms.Select(attrs={
                'class': 'form-select'
            }),

            'department': forms.Select(attrs={
                'class': 'form-select'
            }),

            'employmentType': forms.Select(attrs={
                'class': 'form-select'
            }),

            'relationship': forms.Select(attrs={
                'class': 'form-select'
            }),

            'accountType': forms.Select(attrs={
                'class': 'form-select'
            }),

            'address': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3
            }),

            'photo': forms.FileInput(attrs={
                'class': 'form-control'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for name, field in self.fields.items():
            if name not in [ 'gender', 'department', 'employmentType','relationship', 'accountType']:
                field.widget.attrs.update({
                    'class': 'form-control'
                })