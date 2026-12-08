from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.mixins import LoginRequiredMixin
from employee.models import LeaveRequest, Attendance,AdminAnnouncements
from datetime import timedelta
import holidays
from django.http import JsonResponse
from datetime import date
from django.contrib import messages
from django.utils import timezone
from django.core.paginator import Paginator
from django.contrib import messages
from employeePortal.forms import EmployeeProfile_Form
from employee.models import EmployeeDetails, EmployeeTask



# class EmployeeDashboard(LoginRequiredMixin, View):

#     def get(self, request):
#         today = timezone.localdate()

#         upcoming_holidays = UpcomingHolidays().get_holidays()

#         attendance = Attendance.objects.filter(
#             employee=request.user.employee_details,
#             date=today
#         ).first()
        
#         assigned_tasks = EmployeeTask.objects.filter(
#             employee=request.user.employee_details
#         ).order_by('-id')
#         announcements = AdminAnnouncements.objects.all().order_by('-id')


#         employee = EmployeeDetails.objects.get(user=request.user)

#         employees = EmployeeDetails.objects.exclude(dob__isnull=True)

#         upcoming_birthdays = []

#         for emp in employees:

#             try:
#                 birthday = date(today.year, emp.dob.month, emp.dob.day)
#             except ValueError:
#                 birthday = date(today.year, 2, 28)

#             if birthday < today:

#                 try:
#                     birthday = date(today.year + 1, emp.dob.month, emp.dob.day)
#                 except ValueError:
#                     birthday = date(today.year + 1, 2, 28)

#             days_left = (birthday - today).days

#             if days_left <= 30:

#                 upcoming_birthdays.append({
#                     'name': emp.name,
#                     'photo': emp.photo,
#                     'date': birthday,
#                     'days_left': days_left
#                 })

#         def get_days(x):
#            return x['days_left']
#         upcoming_birthdays.sort(key=get_days)
       
#         return render(request, 'employee_dashboard.html', {
#             'attendance': attendance,
#             'upcoming_holidays': upcoming_holidays,
#             'assigned_tasks': assigned_tasks,
#             'announcements':announcements,
#             'upcoming_birthdays': upcoming_birthdays,
#             'employee': employee,
#         })

#     def post(self, request):
#         today = timezone.localdate()
#         employee = request.user.employee_details
#         action = request.POST.get('action')

#         attendance = Attendance.objects.filter(
#             employee=employee,
#             date=today
#         ).first()

       
#         if action == 'check_in':
#             if not attendance:
#                 Attendance.objects.create(
#                     employee=employee,
#                     check_in=timezone.localtime().time(),
#                     status='Present'
#                 )

#         elif action == 'check_out':
#           if attendance and not attendance.check_out:
#                 attendance.check_out = timezone.localtime().time()
#                 attendance.save()

#         return redirect('employeeDashboard_page')


class EmployeeDashboard(LoginRequiredMixin, View):

    def get(self, request):

        today = timezone.localdate()

        upcoming_holidays = UpcomingHolidays().get_holidays()

        attendance = Attendance.objects.filter(
            employee=request.user.employee_details,
            date=today
        ).first()

        assigned_tasks = EmployeeTask.objects.filter(
            employee=request.user.employee_details
        ).order_by('-id')

        announcements = AdminAnnouncements.objects.all().order_by('-id')

        employee = EmployeeDetails.objects.get(user=request.user)

        employees = EmployeeDetails.objects.exclude(dob__isnull=True)

        upcoming_birthdays = []

        for emp in employees:

            try:
                birthday = date(today.year, emp.dob.month, emp.dob.day)

            except ValueError:
                birthday = date(today.year, 2, 28)

            if birthday < today:

                try:
                    birthday = date(today.year + 1, emp.dob.month, emp.dob.day)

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

        return render(request, 'employee_dashboard.html', {
            'attendance': attendance,
            'upcoming_holidays': upcoming_holidays,
            'assigned_tasks': assigned_tasks,
            'announcements': announcements,
            'upcoming_birthdays': upcoming_birthdays,
            'employee': employee,
        })


    def post(self, request):

        today = timezone.localdate()

        employee = request.user.employee_details

        action = request.POST.get('action')

        attendance = Attendance.objects.filter(
            employee=employee,
            date=today
        ).first()

        if action == 'check_in':

            if not attendance:

                attendance = Attendance.objects.create(
                    employee=employee,
                    date=today,
                    check_in=timezone.localtime().time(),
                    status='Present'
                )

                return JsonResponse({
                    'success': True,
                    'message': 'Check-in successful!',
                    'date': attendance.date.strftime('%Y-%m-%d'),
                    'check_in_time': attendance.check_in.strftime('%H:%M:%S')
                })

            return JsonResponse({
                'success': False,
                'message': 'Already checked in!'
            })


        elif action == 'check_out':

            if attendance and not attendance.check_out:

                attendance.check_out = timezone.localtime().time()

                attendance.save()

                return JsonResponse({
                    'success': True,
                    'message': 'Check-out successful!',
                    'date': attendance.date.strftime('%Y-%m-%d'),
                    'check_in_time': attendance.check_in.strftime('%H:%M:%S'),
                    'check_out_time': attendance.check_out.strftime('%H:%M:%S')
                })

            return JsonResponse({
                'success': False,
                'message': 'Please check in first!'
            })


        return JsonResponse({
            'success': False,
            'message': 'Invalid action'
        })


class EmployeeProfile(LoginRequiredMixin, View):
    def get(self,request):
       employee = EmployeeDetails.objects.get(user=request.user)

       return render(request, 'profile.html', {
            'employee': employee
        })
class EditEmployeeProfile(LoginRequiredMixin, View):

    def get(self, request):

        employee =EmployeeDetails.objects.get(user=request.user)
       
        form = EmployeeProfile_Form(instance=employee)

        return render(request, 'edit_employee_profile.html', {
            'form': form,
            'employee': employee
        })

    def post(self, request):
        employee =EmployeeDetails.objects.get(user=request.user)
        form = EmployeeProfile_Form(
            request.POST,
            request.FILES,
            instance=employee
        )

        if form.is_valid():
            form.save()
            return redirect('profile_page')

        return render(request, 'edit_employee_profile.html', {
            'form': form,
            'employee': employee
        })
class EmployeeTasks(LoginRequiredMixin, View):
        def get(self, request):
            employee =EmployeeDetails.objects.get(user=request.user)
            assigned_tasks = EmployeeTask.objects.filter(
                    employee=request.user.employee_details
                ).order_by('-id')
            return render(request, 'tasks.html', {'assigned_tasks': assigned_tasks,'employee': employee})
class UpdateTaskView(LoginRequiredMixin, View):

    def post(self, request, task_id):
       
        task = EmployeeTask.objects.get(id=task_id,employee__email=request.user.email)
   
        status = request.POST.get('status')

        allowed_status = [
            'Pending',
            'In Progress',
            'Completed'
        ]

        if status in allowed_status:
            task.status = status
            task.save()

            messages.success(request, 'Task updated successfully!')

        return redirect('task_page')

class EmployeeAttendance(LoginRequiredMixin, View):

    def get(self, request):
        employee =EmployeeDetails.objects.get(user=request.user)
        attendance_records = Attendance.objects.filter(
            employee=request.user.employee_details
        ).order_by('-date')

        paginator = Paginator(attendance_records, 5)

        page_number = request.GET.get('page')

        page_obj = paginator.get_page(page_number)

        return render(request, 'my_attendance.html', {
            'attendance_records': page_obj,
            'page_obj': page_obj,
            'employee': employee
        })

class ApplyLeave(LoginRequiredMixin, View):

        def get(self, request):
            employee =EmployeeDetails.objects.get(user=request.user)
            leave_requests = LeaveRequest.objects.filter(
                employee=request.user.employee_details
            ).order_by('-created_at')

            paginator = Paginator(leave_requests, 3)

            page_number = request.GET.get('page')

            page_obj = paginator.get_page(page_number)

            return render(request, 'apply_leave.html', {
                'leave_requests': page_obj,
                'page_obj': page_obj,
                'employee': employee,
            })
        def post(self, request):
            leave_type = request.POST.get('leave_type')
            from_date = request.POST.get('from_date')
            to_date = request.POST.get('to_date')
            reason = request.POST.get('reason')

            if to_date < from_date:
                leave_requests = LeaveRequest.objects.filter(
                    employee=request.user.employee_details
                ).order_by('-created_at')

                return render(request, 'apply_leave.html', {
                    'leave_requests': leave_requests,
                    'error': 'To Date must be after From Date'
                })
            LeaveRequest.objects.create(
                employee=request.user.employee_details,
                leave_type=leave_type,
                from_date=from_date,
                to_date=to_date,
                reason=reason
            )
            return redirect('applyleave_page')


class UpcomingHolidays:

    def get_holidays(self):

        today = timezone.localdate()
        end_date = today + timedelta(days=365)

        festival_holidays = holidays.country_holidays(
            'IN',
            subdiv='TN',
            years=[today.year, today.year + 1]
        )

        holiday_list = []
        current_date = today

        while current_date <= end_date:

            holiday_name = None

            if current_date.weekday() == 5:
                holiday_name = 'Saturday'

            elif current_date.weekday() == 6:
                holiday_name = 'Sunday'

            if current_date in festival_holidays:
                holiday_name = festival_holidays.get(current_date)

            if holiday_name:
                holiday_list.append({
                        'date': current_date,
                        'name': holiday_name
                    })

            current_date += timedelta(days=1)

        return holiday_list[:3]

def EmployeeLogin(request):

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            username=username,
            password=password
        )

        if user is not None:
            if hasattr(user, 'employee_details'):
                login(request, user)
                return redirect('employeeDashboard_page')
            else:
                error = 'Employee account not found'
        else:
            error = 'Invalid username or password'

        return render(request, 'employee_admin.html', {
            'error': error
        })

    return render(request, 'employee_admin.html')
def EmployeeLogout(request):
    logout(request)
    return redirect('employee_login')
