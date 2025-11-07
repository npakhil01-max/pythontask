from django.urls import path
from .views import (
    EmployeeCreateView,
    EmployeeListView,
    EmployeeUpdateView,
    EmployeeDeleteView
)

urlpatterns = [
    path('employee/add/', EmployeeCreateView.as_view(), name='employee-add'),
    path('employee/list/', EmployeeListView.as_view(), name='employee-list'),
    path('employee/update/<int:pk>/', EmployeeUpdateView.as_view(), name='employee-update'),
    path('employee/delete/<int:pk>/', EmployeeDeleteView.as_view(), name='employee-delete'),
]

