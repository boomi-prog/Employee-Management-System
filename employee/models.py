from django.db import models
from django.contrib.auth.hashers import make_password, check_password
from django.conf import settings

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
    user = models.OneToOneField(
    settings.AUTH_USER_MODEL,
    on_delete=models.CASCADE,
    null=True,
    blank=True,
    related_name='employee_details'
)
    name=models.CharField(max_length=200,null=True)
    email=models.EmailField(max_length=254)
    dob=models.DateField(blank=True, null=True)
    phone=models.CharField(max_length=100)
    employeeId=models.CharField( max_length=50,unique=True)
    department = models.CharField(max_length=100, choices=DEPARTMENT_CHOICES)
    gender = models.CharField(max_length=20, choices=GENDER_CHOICES,null=True,
    blank=True)
    employmentType = models.CharField(max_length=30, choices=EMPLOYMENT_TYPE_CHOICES, default='Full Time')
    # designation=models.CharField(max_length=100)
    joiningDate=models.DateField()
    address=models.TextField()
    status=models.CharField(max_length=100,choices=STATUS_CHOICES,default='Active')
    photo=models.ImageField(null=True,upload_to="images/",)
    city = models.CharField(max_length=100, null=True, blank=True)
    state = models.CharField(max_length=100, null=True, blank=True)
    pinCode = models.CharField(max_length=10, null=True, blank=True)

    emergencyContactName = models.CharField(max_length=100, null=True, blank=True)
    emergencyContactNumber = models.CharField(max_length=15, null=True, blank=True)
    relationship = models.CharField(max_length=50, choices=RELATIONSHIP_CHOICES,null=True,blank=True)

    accountHolderName = models.CharField(max_length=100, null=True, blank=True)
    bankName = models.CharField(max_length=100, null=True, blank=True)
    accountNumber = models.CharField(max_length=30, null=True, blank=True)
    ifscCode = models.CharField(max_length=20, null=True, blank=True)
    branchName = models.CharField(max_length=100,null=True, blank=True)
    accountType = models.CharField(max_length=30,choices=ACCOUNT_TYPE_CHOICES,null=True, blank=True)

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