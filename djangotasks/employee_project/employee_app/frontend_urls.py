from django.urls import path
from . import frontend_views

urlpatterns = [
    path('', frontend_views.employee_list, name='employee_list'),
    path('employees/add/', frontend_views.employee_create, name='employee_add'),
    path('employees/<int:pk>/edit/', frontend_views.employee_update, name='employee_edit'),
    path('employees/<int:pk>/delete/', frontend_views.employee_delete, name='employee_delete'),
]
