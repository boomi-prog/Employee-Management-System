from django.urls import path
from .views import *
from .views import EmployeeLogin
urlpatterns = [
    path('dashboard/',EmployeeDashboard.as_view(),name="employeeDashboard_page"),
    path('profile/',EmployeeProfile.as_view(),name="profile_page"),
    path('edit-profile/',EditEmployeeProfile.as_view(),name='editEmployeeProfile'),
    path('tasks/',EmployeeTasks.as_view(),name="task_page"),
    path('update-task/<int:task_id>/', UpdateTaskView.as_view(),name='update_task'),
    path('attendance/',EmployeeAttendance.as_view(),name="attendance_page"),
    path('leave/',ApplyLeave.as_view(),name="applyleave_page"),
    path('login/', EmployeeLogin, name='employee_login'),
    path('logout/', EmployeeLogout, name='employee_logout'),
]
