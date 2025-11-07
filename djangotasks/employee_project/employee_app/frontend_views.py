# employee_app/frontend_views.py
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.db.models import Q
from .models import Employee
from .forms import EmployeeForm

def employee_list(request):
    q = request.GET.get('q', '').strip()
    employees = Employee.objects.all().order_by('-id')
    if q:
        employees = employees.filter(
            Q(name__icontains=q) | Q(email__icontains=q)
        )
    return render(request, 'employee/employee_list.html', {'employees': employees, 'q': q})

def employee_create(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Employee added successfully!')
            return redirect('employee_list')
        messages.error(request, 'Please fix the errors below.')
    else:
        form = EmployeeForm()
    return render(request, 'employee/employee_form.html', {'form': form, 'title': 'Add Employee'})

def employee_update(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        form = EmployeeForm(request.POST, request.FILES, instance=employee)
        if form.is_valid():
            form.save()
            messages.success(request, 'Employee updated successfully!')
            return redirect('employee_list')
        messages.error(request, 'Please fix the errors below.')
    else:
        form = EmployeeForm(instance=employee)
    return render(request, 'employee/employee_form.html', {'form': form, 'title': 'Edit Employee'})

def employee_delete(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        employee.delete()
        messages.success(request, 'Employee deleted successfully!')
        return redirect('employee_list')
    return render(request, 'employee/employee_confirm_delete.html', {'employee': employee})
