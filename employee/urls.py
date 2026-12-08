from django.urls import path
from .views import AssignTaskView
from .views import *

urlpatterns = [
    path('dashboard/',Dashboard.as_view(),name="dashboard_page"),
    path('emp/',Employees.as_view(),name="employee_page"),
    path('add/emp/',AddEmployee.as_view(),name="addemp_page"),
    path('deleteEmployee/<int:id>/',deleteEmployees.as_view(), name='delete_employee'),
    path('dept/',Departments.as_view(),name="dept_page"),
    path('editDepartment/<int:id>/',EditDepartment.as_view(), name='editDepartment'),
    path('deleteDepartment/<int:id>/',DeleteDepartment.as_view(),name='deleteDepartment'),
    path('attendance/',Attendance.as_view(),name="attend_page"),
    path('leave/',LeaveManagement.as_view(),name="leave_page"),
    path('salary/',Salary.as_view(),name="salary_page"),
    path('editSalary/<int:id>/',editSalary.as_view(), name='edit_salary'),
    path('deleteSalary/<int:id>/',deleteSalary.as_view(), name='delete_salary'),
    path('assign-task/', AssignTaskView.as_view(), name='assign_task'),
    path('announce/',Announcements.as_view(),name="announce_page"),
    path("editAnnounce/<int:id>/",EditAnnounce.as_view(),name="edit_announce"),
    path("deleteAnnounce/<int:id>/",DeleteAnnounce.as_view(),name="delete_announce"),
    path('create-admin/', CreateAdmin.as_view(), name='create_admin'),
    path('admin-login/', AdminLogin.as_view(), name='admin_login'),
    path('leave-action/<int:leave_id>/<str:status>/', LeaveAction.as_view(),name='leave_action'),
    path('assignTasks/',AssignTasks.as_view(),name="assign_task_page"),
]
