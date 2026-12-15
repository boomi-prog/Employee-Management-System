from django.db import models
from django.core.validators import (
    MinValueValidator,
    MaxValueValidator,
    RegexValidator
)
from django.core.exceptions import ValidationError
from django.utils import timezone
from django.contrib.auth.hashers import make_password, check_password
from django.conf import settings

# class EmployeeDetails(models.Model):
#     STATUS_CHOICES = [
#         ('Active', 'Active'),
#         ('Inactive', 'Inactive'),
#         ('On Leave', 'On Leave'),
#     ]
#     GENDER_CHOICES = [
#         ('Male', 'Male'),
#         ('Female', 'Female'),
#         ('Other', 'Other'),
#         ]
#     EMPLOYMENT_TYPE_CHOICES = [
#         ('Full Time', 'Full Time'),
#         ('Part Time', 'Part Time'),
#         ('Contract', 'Contract'),
#         ('Internship', 'Internship'),
#         ]
    
#     DEPARTMENT_CHOICES = [
#     ('HR', 'HR'),
#     ('IT', 'IT'),
#     ('Python Developer', 'Python Developer'),
#     ('Frontend Developer', 'Frontend Developer'),
#     ('Backend Developer', 'Backend Developer'),
#     ('Finance', 'Finance'),
#     ('Marketing', 'Marketing'),
#     ]
#     RELATIONSHIP_CHOICES = [
#     ('Father', 'Father'),
#     ('Mother', 'Mother'),
#     ('Husband', 'Husband'),
#     ('Wife', 'Wife'),
#     ('Other', 'Other'),
#     ]
   
#     ACCOUNT_TYPE_CHOICES = [
#     ('Savings', 'Savings'),
#     ('Current', 'Current'),
#     ('Salary', 'Salary'),
#      ]
#     user = models.OneToOneField(
#     settings.AUTH_USER_MODEL,
#     on_delete=models.CASCADE,
#     null=True,
#     blank=True,
#     related_name='employee_details'
# )
#     name=models.CharField(max_length=200,null=True)
#     email=models.EmailField(max_length=254)
#     dob=models.DateField(blank=True, null=True)
#     phone=models.CharField(max_length=100)
#     employeeId=models.CharField( max_length=50,unique=True)
#     department = models.CharField(max_length=100, choices=DEPARTMENT_CHOICES)
#     gender = models.CharField(max_length=20, choices=GENDER_CHOICES,null=True,
#     blank=True)
#     employmentType = models.CharField(max_length=30, choices=EMPLOYMENT_TYPE_CHOICES, default='Full Time')
#     # designation=models.CharField(max_length=100)
#     joiningDate=models.DateField()
#     address=models.TextField()
#     status=models.CharField(max_length=100,choices=STATUS_CHOICES,default='Active')
#     photo=models.ImageField(null=True,upload_to="images/",)
#     city = models.CharField(max_length=100, null=True, blank=True)
#     state = models.CharField(max_length=100, null=True, blank=True)
#     pinCode = models.CharField(max_length=10, null=True, blank=True)
#     emergencyContactName = models.CharField(max_length=100, null=True, blank=True)
#     emergencyContactNumber = models.CharField(max_length=15, null=True, blank=True)
#     relationship = models.CharField(max_length=50, choices=RELATIONSHIP_CHOICES,null=True,blank=True)
#     accountHolderName = models.CharField(max_length=100, null=True, blank=True)
#     bankName = models.CharField(max_length=100, null=True, blank=True)
#     accountNumber = models.CharField(max_length=30, null=True, blank=True)
#     ifscCode = models.CharField(max_length=20, null=True, blank=True)
#     branchName = models.CharField(max_length=100,null=True, blank=True)
#     accountType = models.CharField(max_length=30,choices=ACCOUNT_TYPE_CHOICES,null=True, blank=True)

#     def __str__(self):
#         return self.name

class EmployeeDetails(models.Model):

    STATUS_CHOICES = [
        ('Active', 'Active'),
        ('Inactive', 'Inactive'),
        ('On Leave', 'On Leave'),
    ]

    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]

    EMPLOYMENT_TYPE_CHOICES = [
        ('Full Time', 'Full Time'),
        ('Part Time', 'Part Time'),
        ('Contract', 'Contract'),
        ('Internship', 'Internship'),
    ]

    DEPARTMENT_CHOICES = [
        ('HR', 'HR'),
        ('IT', 'IT'),
        ('Python Developer', 'Python Developer'),
        ('Frontend Developer', 'Frontend Developer'),
        ('Backend Developer', 'Backend Developer'),
        ('Finance', 'Finance'),
        ('Marketing', 'Marketing'),
    ]

    RELATIONSHIP_CHOICES = [
        ('Father', 'Father'),
        ('Mother', 'Mother'),
        ('Husband', 'Husband'),
        ('Wife', 'Wife'),
        ('Other', 'Other'),
    ]

    ACCOUNT_TYPE_CHOICES = [
        ('Savings', 'Savings'),
        ('Current', 'Current'),
        ('Salary', 'Salary'),
    ]

    # USER RELATIONSHIP

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='employee_details'
    )

    # EMPLOYEE BASIC DETAILS

    name = models.CharField(
        max_length=200,
        null=True,
        validators=[
            RegexValidator(
                regex=r"^[A-Za-z]+(?:[A-Za-z .'-]*[A-Za-z])?$",
                message="Name should contain only letters and valid name characters."
            )
        ]
    )

    email = models.EmailField(
        max_length=254
    )

    dob = models.DateField(
        blank=True,
        null=True
    )

    phone = models.CharField(
        max_length=100,
        validators=[
            RegexValidator(
                regex=r'^[6-9]\d{9}$',
                message="Enter a valid 10-digit mobile number."
            )
        ]
    )

    employeeId = models.CharField(
        max_length=50,
        unique=True,
        validators=[
            RegexValidator(
                regex=r'^EMP\d{3,}$',
                message="Employee ID must be like EMP001."
            )
        ]
    )

    department = models.CharField(
        max_length=100,
        choices=DEPARTMENT_CHOICES
    )

    gender = models.CharField(
        max_length=20,
        choices=GENDER_CHOICES,
        null=True,
        blank=True
    )

    employmentType = models.CharField(
        max_length=30,
        choices=EMPLOYMENT_TYPE_CHOICES,
        default='Full Time'
    )

    joiningDate = models.DateField()

    address = models.TextField()

    status = models.CharField(
        max_length=100,
        choices=STATUS_CHOICES,
        default='Active'
    )

    photo = models.ImageField(
        null=True,
        upload_to="images/"
    )

    # ADDRESS DETAILS

    city = models.CharField(
        max_length=100,
        null=True,
        blank=True
    )

    state = models.CharField(
        max_length=100,
        null=True,
        blank=True
    )

    pinCode = models.CharField(
        max_length=10,
        null=True,
        blank=True,
        validators=[
            RegexValidator(
                regex=r'^\d{6}$',
                message="PIN code must contain exactly 6 digits."
            )
        ]
    )

    # EMERGENCY CONTACT DETAILS

    emergencyContactName = models.CharField(
        max_length=100,
        null=True,
        blank=True,
        validators=[
            RegexValidator(
                regex=r"^[A-Za-z]+(?:[A-Za-z .'-]*[A-Za-z])?$",
                message="Enter a valid emergency contact name."
            )
        ]
    )

    emergencyContactNumber = models.CharField(
        max_length=15,
        null=True,
        blank=True,
        validators=[
            RegexValidator(
                regex=r'^[6-9]\d{9}$',
                message="Emergency number must be a valid 10-digit mobile number."
            )
        ]
    )

    relationship = models.CharField(
        max_length=50,
        choices=RELATIONSHIP_CHOICES,
        null=True,
        blank=True
    )

    # BANK DETAILS

    accountHolderName = models.CharField(
        max_length=100,
        null=True,
        blank=True,
        validators=[
            RegexValidator(
                regex=r"^[A-Za-z]+(?:[A-Za-z .'-]*[A-Za-z])?$",
                message="Account holder name should contain only letters."
            )
        ]
    )

    bankName = models.CharField(
        max_length=100,
        null=True,
        blank=True
    )

    accountNumber = models.CharField(
        max_length=30,
        null=True,
        blank=True,
        validators=[
            RegexValidator(
                regex=r'^\d{9,18}$',
                message="Account number must contain 9 to 18 digits."
            )
        ]
    )

    ifscCode = models.CharField(
        max_length=20,
        null=True,
        blank=True,
        validators=[
            RegexValidator(
                regex=r'^[A-Z]{4}0[A-Z0-9]{6}$',
                message="Enter a valid 11-character IFSC code."
            )
        ]
    )

    branchName = models.CharField(
        max_length=100,
        null=True,
        blank=True
    )

    accountType = models.CharField(
        max_length=30,
        choices=ACCOUNT_TYPE_CHOICES,
        null=True,
        blank=True
    )

    # CUSTOM MODEL VALIDATIONS

    def clean(self):

        super().clean()

        today = timezone.localdate()

        # 1. DOB VALIDATION

        if self.dob and self.dob >= today:

            raise ValidationError({
                'dob': 'Date of birth must be in the past.'
            })

        # 2. JOINING DATE VALIDATION

        if self.joiningDate and self.joiningDate > today:

            raise ValidationError({
                'joiningDate': 'Joining date cannot be in the future.'
            })

        # 3. JOINING DATE MUST BE AFTER DOB

        if self.dob and self.joiningDate:

            if self.joiningDate <= self.dob:

                raise ValidationError({
                    'joiningDate': 'Joining date must be after date of birth.'
                })

        # 4. BANK DETAILS VALIDATION

        bank_fields = [
            self.accountHolderName,
            self.bankName,
            self.accountNumber,
            self.ifscCode,
            self.branchName,
            self.accountType,
        ]

        if any(bank_fields) and not all(bank_fields):

            raise ValidationError(
                "Please fill in all bank details or leave all bank fields empty."
            )

        # 5. EMERGENCY CONTACT VALIDATION

        emergency_fields = [
            self.emergencyContactName,
            self.emergencyContactNumber,
            self.relationship,
        ]

        if any(emergency_fields) and not all(emergency_fields):

            raise ValidationError(
                "Please fill in all emergency contact details or leave them empty."
            )

    def __str__(self):
        return self.name

class DepartmentsList(models.Model):
    dept_name=models.CharField(max_length=50,null=True)
    description=models.TextField(max_length=50,null=True)
    total_employees=models.CharField(max_length=50,null=True)


    def __str__(self):
        return self.dept_name


class EmployeeTask(models.Model):

    PRIORITY_CHOICES = [
        ('High', 'High'),
        ('Medium', 'Medium'),
        ('Low', 'Low'),
    ]
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('In Progress', 'In Progress'),
        ('Completed', 'Completed'),
    ]

    employee = models.ForeignKey(
        'employee.EmployeeDetails',
        on_delete=models.CASCADE,
        related_name='tasks'
    )

    title = models.CharField(max_length=200)
    description = models.TextField()
    due_date = models.DateField()
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
class LeaveRequest(models.Model):

    LEAVE_CHOICES = [
        ('Casual Leave', 'Casual Leave'),
        ('Sick Leave', 'Sick Leave'),
    ]

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
    ]

    employee = models.ForeignKey(
        EmployeeDetails,
        on_delete=models.CASCADE,
        related_name='leave_requests'
    )

    leave_type = models.CharField(
        max_length=50,
        choices=LEAVE_CHOICES
    )

    from_date = models.DateField()

    to_date = models.DateField()

    reason = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.employee.name} - {self.leave_type}"
class AdminDetails(models.Model):
    admin_name = models.CharField(max_length=100)
    username = models.CharField(max_length=100, unique=True)
    password = models.CharField(max_length=128)
    email = models.EmailField(unique=True)

    def save(self, *args, **kwargs):
        if not self.password.startswith('pbkdf2_sha256$'):
            self.password = make_password(self.password)
        super().save(*args, **kwargs)

    def check_admin_password(self, raw_password):
        return check_password(raw_password, self.password)

    def __str__(self):
        return self.username
class Attendance(models.Model):

    STATUS_CHOICES = [
        ('Present', 'Present'),
        ('Absent', 'Absent'),
    ]

    employee = models.ForeignKey(
        EmployeeDetails,
        on_delete=models.CASCADE,
        related_name='attendance_records'
    )

    date = models.DateField(auto_now_add=True)

    check_in = models.TimeField(null=True, blank=True)

    check_out = models.TimeField(null=True, blank=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Present'
    )

    def __str__(self):
        return f"{self.employee.name} - {self.date}"
class AdminAnnouncements(models.Model):
    title=models.TextField(max_length=100,null=True)
    message=models.TextField(max_length=100,null=True)
    validity=models.DateField(blank=True,null=True)

    def __str__(self):
        return self.title
class SalaryDetails(models.Model):
    employee_name=models.CharField(max_length=50)
    basic_salary=models.IntegerField()
    allowance=models.IntegerField()
    deduction=models.IntegerField()
    net_salary=models.IntegerField()

    def __str__(self):
        return self.employee_name