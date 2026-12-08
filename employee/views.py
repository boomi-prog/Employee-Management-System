from django.shortcuts import render
from django.shortcuts import render,redirect
from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from datetime import date, time, timedelta
from .models import EmployeeDetails
from .models import AdminAnnouncements
from .models import DepartmentsList
from .models import SalaryDetails
from .forms import Employee_Form
from .forms import EmployeeEditForm
from .forms import Departments_Form
from .models import AdminDetails
from .models import Attendance as AttendanceRecord
from django.contrib.auth.models import User
from .models import LeaveRequest
from django.db import transaction
from django.contrib import messages
from .models import EmployeeTask
from django.utils import timezone

class Dashboard(View):

    def get(self, request):

        today = date.today()
        employee_data = []

        for month in range(1, 13):

            count = EmployeeDetails.objects.filter(
                joiningDate__year=today.year,
                joiningDate__month=month
            ).count()

            employee_data.append(count)

        pending_leaves = LeaveRequest.objects.filter(
            status='Pending'
        ).order_by('-id')[:2]

        pending_count = LeaveRequest.objects.filter(
            status='Pending'
        ).count()

        on_time = AttendanceRecord.objects.filter(
            date=today,
            check_in__lte=time(9, 0)
        ).count()

        late_arrivals = AttendanceRecord.objects.filter(
            date=today,
            check_in__gt=time(9, 0)
        ).count()

        early_checkout = AttendanceRecord.objects.filter(
            date=today,
            check_out__lt=time(18, 0)
        ).count()

        employees = EmployeeDetails.objects.exclude(
            dob__isnull=True
        )

        upcoming_birthdays = []

        for emp in employees:

            try:
                birthday = date(
                    today.year,
                    emp.dob.month,
                    emp.dob.day
                )

            except ValueError:
                birthday = date(today.year, 2, 28)

            if birthday < today:

                try:
                    birthday = date(
                        today.year + 1,
                        emp.dob.month,
                        emp.dob.day
                    )

                except ValueError:
                    birthday = date(today.year + 1, 2, 28)

            days_left = (birthday - today).days

            if days_left <= 30:

                upcoming_birthdays.append({
                    'name': emp.name,
                    'photo': emp.photo,
                    'date': birthday,
                    'days_left': days_left
                })

        def get_days(x):
            return x['days_left']

        upcoming_birthdays.sort(key=get_days)
       
        recent_employees = EmployeeDetails.objects.order_by('-id')[:5]
       
        today = timezone.localdate()

        week_start = today - timedelta(days=today.weekday())

        attendance_records = AttendanceRecord.objects.filter(
            date__range=[week_start, today]
        ).exclude(
            check_in__isnull=True
        )

        days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']

        hours = [11, 10, 9, 8]

        attendance_data = {
            hour: [0] * 7 for hour in hours
        }

        for record in attendance_records:

            weekday = record.date.weekday()
            hour = record.check_in.hour

            if hour in hours:
                attendance_data[hour][weekday] += 1
        heatmap_rows = []

        for hour in hours:

            cells = []

            for count in attendance_data[hour]:

                if count == 0:
                    level = 'h1'
                elif count == 1:
                    level = 'h2'
                elif count == 2:
                    level = 'h3'
                elif count == 3:
                    level = 'h4'
                else:
                    level = 'h5'

                cells.append(level)

            heatmap_rows.append({
                'hour': f'{hour:02d}.00',
                'cells': cells
            })

        context = {
            'upcoming_birthdays': upcoming_birthdays,
            'recent_employees': recent_employees,
            'employee_data': employee_data,
            'pending_leaves': pending_leaves,
            'pending_count': pending_count,
            'on_time': on_time,
            'late_arrivals': late_arrivals,
            'early_checkout': early_checkout,
            'days': days,
            'heatmap_rows': heatmap_rows,
        }

        return render(request, 'dashboard.html', context)


class AddEmployee(View):

    def get(self, request):
        context = {
            'employee_form': Employee_Form()
        }
        return render(request, 'add_employee.html', context)

    def post(self, request):

        employee_form = Employee_Form(request.POST, request.FILES)

        if employee_form.is_valid():

            username = employee_form.cleaned_data['username']
            password = employee_form.cleaned_data['password']
            email = employee_form.cleaned_data['email']


            if User.objects.filter(username=username).exists():

                employee_form.add_error(
                    'username',
                    'Username already exists'
                )

                return render(request, 'add_employee.html', {
                    'employee_form': employee_form
                })

            try:
                with transaction.atomic():

                    user = User.objects.create_user(
                        username=username,
                        password=password,
                        email=email
                    )

                
                    employee = employee_form.save(commit=False)
                    employee.user = user
                    employee.save()

                return redirect('/admin-portal/emp/')

            except Exception as e:

                print("SAVE ERROR:", e)

                return render(request, 'add_employee.html', {
                    'employee_form': employee_form,
                    'error': str(e)
                })

        else:

            print("FORM ERRORS:", employee_form.errors)

            return render(request, 'add_employee.html', {
                'employee_form': employee_form
            })

class Employees(View):

    def get(self, request):
        employees = EmployeeDetails.objects.all()

        for employee in employees:
            employee.edit_form = EmployeeEditForm(instance=employee)

        context = {
            'employees': employees
        }

        return render(request, 'employees.html', context)

    def post(self, request):
        employee_id = request.POST.get('employee_id')

        employee = get_object_or_404(
            EmployeeDetails,
            id=employee_id
        )
        employee_form = EmployeeEditForm(
            request.POST,
            request.FILES,
            instance=employee
        )

        if employee_form.is_valid():
            employee_form.save()
            messages.success(request, 'Employee Updated Successfully!')
            return redirect('employee_page')
        employees = EmployeeDetails.objects.all()
        for emp in employees:
            if emp.id == employee.id:
                emp.edit_form = employee_form
            else:
                emp.edit_form = EmployeeEditForm(instance=emp)
        context = {
            'employees': employees
        }
        return render(request, 'employees.html', context)
class deleteEmployees(View):
    def post(self,request,id):
      emp_details = get_object_or_404(EmployeeDetails,id=id) 
      emp_details.delete()
      return redirect("employee_page")
class AssignTasks(View):
    def get(self, request):
        employees = EmployeeDetails.objects.all()
        tasks = EmployeeTask.objects.all().order_by('-id')

        return render(request, 'assign_task.html', {
            'employees': employees,
            'tasks': tasks,
        })

    def post(self, request):

        employee_id = request.POST.get('emp_task')
        title = request.POST.get('task_title')
        description = request.POST.get('task_description')
        due_date = request.POST.get('due_date')
        priority = request.POST.get('priority')

        employee = get_object_or_404(
            EmployeeDetails,
            id=employee_id
        )

        EmployeeTask.objects.create(
            employee=employee,
            title=title,
            description=description,
            due_date=due_date,
            priority=priority,
            status='Pending'
        )
        messages.success(request, 'Task Assigned Successfully!')
        return redirect('assign_task_page')
class Announcements(View):
    def get(self,request):
        announce=AdminAnnouncements.objects.all()
        context={
            "announces":announce
        }
        return render(request,'admin_announcements.html',context)
    def post(self,request):
       title=request.POST.get("title")
       message=request.POST.get("message")
       validity=request.POST.get("validity-date")
       AdminAnnouncements.objects.create(
           title=title,
           message=message,
           validity=validity
       )
       return redirect("announce_page")
class EditAnnounce(View):
    def post(self,request,id):
        editAnnouncement=AdminAnnouncements.objects.get(id=id)
        editAnnouncement.title=request.POST.get("title")
        editAnnouncement.message=request.POST.get("message")
        editAnnouncement.validity=request.POST.get("validity-date")
        editAnnouncement.save()
        return redirect("announce_page")
class DeleteAnnounce(View):
    def post(self,request,id):
        editAnnouncement=AdminAnnouncements.objects.get(id=id)
        editAnnouncement.delete()
        return redirect("announce_page")
class Departments(View):
    def get(self,request):
        context={
            "department_form":Departments_Form(),
            "departments":DepartmentsList.objects.all()
        }
        return render(request,'department.html',context)
    def post(self,request):
        department_form=Departments_Form(request.POST)
        if department_form.is_valid():
            department_form.save()
            return redirect("/admin-portal/dept/")
        
        context={
               "department_form":Departments_Form(),
               "departments":DepartmentsList.objects.all()
            }
        return render(request,'department.html',context)

class EditDepartment(View):

    def post(self, request, id):

        department = get_object_or_404(DepartmentsList, id=id)

        department.dept_name = request.POST.get('dept_name')
        department.description = request.POST.get('description')
        department.total_employees = request.POST.get('total_employees')

        department.save()

        return redirect('dept_page')
class DeleteDepartment(View):

    def post(self, request, id):

        department = get_object_or_404(DepartmentsList, id=id)
        department.delete()

        return redirect('dept_page')
class AssignTaskView(View):

    def get(self, request):

        employees = EmployeeDetails.objects.all()

        print("EMPLOYEE COUNT:", employees.count())

        for emp in employees:
            print("EMPLOYEE NAME:", emp.name, "ID:", emp.id)

        tasks = EmployeeTask.objects.all().order_by('-id')

        return render(request, 'assign_task.html', {
            'employees': employees,
            'tasks': tasks,
        })
    def post(self, request):
        employee_id = request.POST.get('emp_task')
        title = request.POST.get('task_title')
        description = request.POST.get('task_description')
        due_date = request.POST.get('due_date')
        priority = request.POST.get('priority')

        employee = get_object_or_404(
            EmployeeDetails,
            id=employee_id
        )

        EmployeeTask.objects.create(
            employee=employee,
            title=title,
            description=description,
            due_date=due_date,
            priority=priority,
            status='Pending'
        )

        messages.success(request, 'Task Assigned Successfully!')

        return redirect('assign_task')

class Attendance(View):
    def get(self, request):
        attendance_records = AttendanceRecord.objects.select_related(
            'employee'
        ).order_by('-date')

        return render(request, 'attendance.html', {
            'attendance_records': attendance_records
        })
class LeaveManagement(View):

    def get(self, request):
        leave_requests = LeaveRequest.objects.select_related(
            'employee'
        ).order_by('-created_at')

        return render(request, "leavemanagement.html", {
            'leave_requests': leave_requests
        })
class LeaveAction(View):
    def post(self, request, leave_id, status):
        if status in ['Approved', 'Rejected']:
            LeaveRequest.objects.filter(
                id=leave_id,
                status='Pending'
            ).update(status=status)
        return redirect('leave_page')
class Salary(View):
    def get(self,request):
        salary_details=SalaryDetails.objects.all()
        context={
            "salary_details":salary_details
        }
        return render(request,"Salary.html",context)
    def post(self,request):
        employee_name=request.POST.get("employee_name")
        basic_salary=request.POST.get("basic_salary")
        allowance=request.POST.get("allowance")
        deduction=request.POST.get("deduction")
        net_salary=request.POST.get("net_salary")

        SalaryDetails.objects.create(
            employee_name=employee_name,
            basic_salary=basic_salary,
            allowance=allowance,
            deduction=deduction,
            net_salary=net_salary
        )
        messages.success(request, 'Salary Added Successfully!')
        return redirect("salary_page")
class editSalary(View):
    def post(self,request,id):
        Salary = get_object_or_404(SalaryDetails,id=id)
        Salary.employee_name=request.POST.get("employee_name")
        Salary.basic_salary=request.POST.get("basic_salary")
        Salary.allowance=request.POST.get("allowance")
        Salary.deduction=request.POST.get("deduction")
        Salary.net_salary=request.POST.get("net_salary")
        Salary.save()
        return redirect("salary_page")
class deleteSalary(View):
    def post(self,request,id):
       Salary = get_object_or_404(SalaryDetails,id=id) 
       Salary.delete()
       return redirect("salary_page")
class CreateAdmin(View):
    def get(self, request):
        return render(request, 'create_admin.html')

    def post(self, request):
        AdminDetails.objects.create(
            admin_name=request.POST.get('admin_name'),
            username=request.POST.get('username'),
            password=request.POST.get('password'),
            email=request.POST.get('email')
        )
        return redirect('admin_login')


class AdminLogin(View):
    def get(self, request):
        return render(request, 'admin_login.html')
    def post(self, request):
        username = request.POST.get('username')
        password = request.POST.get('password')
        try:
            admin = AdminDetails.objects.get(username=username)

            if admin.check_admin_password(password):
                request.session['admin_id'] = admin.id
                return redirect('dashboard_page')

            error = "Invalid password"

        except AdminDetails.DoesNotExist:
            error = "Invalid username"

        return render(
            request,
            'admin_login.html',
            {'error': error}
        )