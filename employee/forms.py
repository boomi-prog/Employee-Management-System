from django import forms
from .models import *
from django.contrib.auth.models import User
from django import forms
from .models import EmployeeDetails
from django import forms
from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator
from django.utils import timezone

# class Employee_Form(forms.ModelForm):
#     username = forms.CharField(
#         widget=forms.TextInput(attrs={
#             'class': 'form-control',
#             'placeholder': 'Create username'
#         })
#     )

#     password = forms.CharField(
#             widget=forms.PasswordInput(attrs={
#                 'class': 'form-control',
#                 'placeholder': 'Create password'
#             })
#         )


#     class Meta:
#         model = EmployeeDetails

#         fields = [
#             'name',
#             'email',
#             'dob',
#             'phone',
#             'employeeId',
#             'gender',
#             'department',
#             'joiningDate',
#             'employmentType',
#             'address',
#             'city',
#             'state',
#             'pinCode',
#             'emergencyContactName',
#             'emergencyContactNumber',
#             'relationship',
#             'accountHolderName',
#             'bankName',
#             'accountNumber',
#             'ifscCode',
#             'branchName',
#             'accountType',
#             'photo',
#             'status',
#             'username',
#             'password',
#         ]

#         widgets = {

#             'name': forms.TextInput(attrs={
#                 'class': 'form-control',
#                 'placeholder': 'Enter employee name'
#             }),

#             'email': forms.EmailInput(attrs={
#                 'class': 'form-control',
#                 'placeholder': 'Enter email address'
#             }),

#             'dob': forms.DateInput(attrs={
#                 'class': 'form-control',
#                 'type': 'date'
#             }),

#             'phone': forms.TextInput(attrs={
#                 'class': 'form-control',
#                 'placeholder': 'Enter phone number'
#             }),

#             'employeeId': forms.TextInput(attrs={
#                 'class': 'form-control',
#                 'placeholder': 'Enter employee ID'
#             }),

#             'gender': forms.Select(attrs={
#                 'class': 'form-select'
#             }),

#             'department': forms.Select(attrs={
#                 'class': 'form-select'
#             }),

#             'joiningDate': forms.DateInput(attrs={
#                 'class': 'form-control',
#                 'type': 'date'
#             }),

#             'employmentType': forms.Select(attrs={
#                 'class': 'form-select'
#             }),

#             'address': forms.Textarea(attrs={
#                 'class': 'form-control',
#                 'rows': 3,
#                 'placeholder': 'Enter address'
#             }),

#             'city': forms.TextInput(attrs={
#                 'class': 'form-control',
#                 'placeholder': 'Enter city'
#             }),

#             'state': forms.TextInput(attrs={
#                 'class': 'form-control',
#                 'placeholder': 'Enter state'
#             }),

#             'pinCode': forms.TextInput(attrs={
#                 'class': 'form-control',
#                 'placeholder': 'Enter pin code'
#             }),
#             'photo': forms.FileInput(attrs={
#                 'class': 'form-control'
#              }),
#             'emergencyContactName': forms.TextInput(attrs={
#                 'class': 'form-control',
#                 'placeholder': 'Emergency contact name'
#             }),

#             'emergencyContactNumber': forms.TextInput(attrs={
#                 'class': 'form-control',
#                 'placeholder': 'Emergency contact number'
#             }),

#             'relationship': forms.Select(attrs={
#                 'class': 'form-select'
#             }),

#             'accountHolderName': forms.TextInput(attrs={
#                 'class': 'form-control',
#                 'placeholder': 'Account holder name'
#             }),

#             'bankName': forms.TextInput(attrs={
#                 'class': 'form-control',
#                 'placeholder': 'Enter bank name'
#             }),

#             'accountNumber': forms.TextInput(attrs={
#                 'class': 'form-control',
#                 'placeholder': 'Enter account number'
#             }),

#             'ifscCode': forms.TextInput(attrs={
#                 'class': 'form-control',
#                 'placeholder': 'Enter IFSC code'
#             }),

#             'branchName': forms.TextInput(attrs={
#                 'class': 'form-control',
#                 'placeholder': 'Enter branch name'
#             }),

#             'accountType': forms.Select(attrs={
#                 'class': 'form-select'
#             }),

#             'photo': forms.FileInput(attrs={
#                 'class': 'form-control'
#             }),

#             'status': forms.Select(attrs={
#                 'class': 'form-select'
#             }),
#         }



class Employee_Form(forms.ModelForm):

    username = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Create username'
        })
    )

    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Create password'
        })
    )

    class Meta:
        model = EmployeeDetails

        fields = [
            'name', 'email', 'dob', 'phone', 'employeeId',
            'gender', 'department', 'joiningDate',
            'employmentType', 'address', 'city', 'state',
            'pinCode', 'emergencyContactName',
            'emergencyContactNumber', 'relationship',
            'accountHolderName', 'bankName', 'accountNumber',
            'ifscCode', 'branchName', 'accountType',
            'photo', 'status', 'username', 'password'
        ]

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter employee name'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter email address'
            }),
            'dob': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter phone number'
            }),
            'employeeId': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter employee ID'
            }),
            'gender': forms.Select(attrs={
                'class': 'form-select'
            }),
            'department': forms.Select(attrs={
                'class': 'form-select'
            }),
            'joiningDate': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'employmentType': forms.Select(attrs={
                'class': 'form-select'
            }),
            'address': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Enter address'
            }),
            'city': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter city'
            }),
            'state': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter state'
            }),
            'pinCode': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter pin code'
            }),
            'emergencyContactName': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Emergency contact name'
            }),
            'emergencyContactNumber': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Emergency contact number'
            }),
            'relationship': forms.Select(attrs={
                'class': 'form-select'
            }),
            'accountHolderName': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Account holder name'
            }),
            'bankName': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter bank name'
            }),
            'accountNumber': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter account number'
            }),
            'ifscCode': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter IFSC code'
            }),
            'branchName': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter branch name'
            }),
            'accountType': forms.Select(attrs={
                'class': 'form-select'
            }),
            'photo': forms.FileInput(attrs={
                'class': 'form-control'
            }),
            'status': forms.Select(attrs={
                'class': 'form-select'
            }),
        }

    def clean_name(self):
        name = self.cleaned_data.get('name')

        validator = RegexValidator(
            regex=r"^[A-Za-z]+(?:[A-Za-z .'-]*[A-Za-z])?$",
            message="Enter a valid name."
        )
        validator(name)

        return name

    def clean_email(self):
        email = self.cleaned_data.get('email')

        if EmployeeDetails.objects.filter(
            email__iexact=email
        ).exists():
            raise ValidationError("Email already exists.")

        return email

    def clean_phone(self):
        phone = self.cleaned_data.get('phone')

        if not phone.isdigit() or len(phone) != 10 or phone[0] not in '6789':
            raise ValidationError("Enter a valid 10 digit phone number.")

        return phone

    def clean_employeeId(self):
        employee_id = self.cleaned_data.get('employeeId')

        if not employee_id.startswith('EMP') or not employee_id[3:].isdigit() or len(employee_id) < 6:
            raise ValidationError("Employee ID should be like EMP001.")

        return employee_id

    def clean_pinCode(self):
        pin = self.cleaned_data.get('pinCode')

        if pin and (not pin.isdigit() or len(pin) != 6):
            raise ValidationError("PIN code must contain 6 digits.")

        return pin

    def clean_username(self):
        username = self.cleaned_data.get('username')

        if User.objects.filter(username__iexact=username).exists():
            raise ValidationError("Username already exists.")

        if len(username) < 5:
            raise ValidationError("Username must contain at least 5 characters.")

        return username

    def clean_password(self):
        password = self.cleaned_data.get('password')

        if len(password) < 8:
            raise ValidationError("Password must contain at least 8 characters.")

        if not any(char.isdigit() for char in password):
            raise ValidationError("Password must contain at least one number.")

        if not any(char.isalpha() for char in password):
            raise ValidationError("Password must contain at least one letter.")

        return password

    def clean(self):
        cleaned_data = super().clean()

        dob = cleaned_data.get('dob')
        joining_date = cleaned_data.get('joiningDate')

        if dob and joining_date:
            if joining_date <= dob:
                self.add_error(
                    'joiningDate',
                    "Joining date must be after date of birth."
                )

        return cleaned_data

class EmployeeEditForm(forms.ModelForm):

    class Meta:
        model = EmployeeDetails
        fields = [
            
            'name',
            'email',
            'dob',
            'department',
            'phone',
            'status'
        ]

        widgets = {
          
            'name': forms.TextInput(attrs={
                'class': 'form-control'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control'
            }),
            'dob': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'department': forms.Select(attrs={
                'class': 'form-select'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control'
            }),
            'status': forms.Select(attrs={
                'class': 'form-select'
            })
        }
class Departments_Form(forms.ModelForm):
    class Meta:
        model=DepartmentsList
        fields='__all__'

        widgets = {
                    'dept_name': forms.TextInput(attrs={
                        'class': 'form-control my-3',
                        'placeholder': 'Enter department name'
                    }),
                    'description': forms.TextInput(attrs={
                        'class': 'form-control  my-3',
                        'placeholder': 'Enter description'
                    }),
                    'total_employees': forms.TextInput(attrs={
                        'class': 'form-control  my-3',
                        'placeholder': 'Enter total no.of employees'
                    })
        }
class Task_Form(forms.ModelForm):

    class Meta:
        model = EmployeeTask
        fields = ['employee', 'title', 'description', 'due_date', 'priority']

        widgets = {
            'employee': forms.Select(attrs={
                'class': 'form-select',
            }),

            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Task Title'
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Enter Task Description'
            }),

            'due_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),

            'priority': forms.Select(attrs={
                'class': 'form-select'
            }),
        }