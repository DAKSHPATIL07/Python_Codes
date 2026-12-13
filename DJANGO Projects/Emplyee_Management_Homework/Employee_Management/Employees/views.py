from django.contrib import messages
from django.db.models import Q
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from .forms import EmployeeForm
from .models import Employee


class EmployeeListView(ListView):
    model = Employee
    template_name = "Employees/employee_list.html"
    context_object_name = "employees"
    paginate_by = 10

    def get_queryset(self):
        queryset = Employee.objects.select_related("department")
        search = self.request.GET.get("q", "").strip()
        if search:
            queryset = queryset.filter(
                Q(emp_name__icontains=search) |
                Q(department__dept_name__icontains=search)
            )
        return queryset


class EmployeeDetailView(DetailView):
    model = Employee
    template_name = "Employees/employee_detail.html"
    context_object_name = "employee"


class EmployeeCreateView(CreateView):
    model = Employee
    form_class = EmployeeForm
    template_name = "Employees/employee_form.html"
    success_url = reverse_lazy("employee_list")

    def form_valid(self, form):
        messages.success(self.request, "Employee added successfully.")
        return super().form_valid(form)


class EmployeeUpdateView(UpdateView):
    model = Employee
    form_class = EmployeeForm
    template_name = "Employees/employee_form.html"
    success_url = reverse_lazy("employee_list")

    def form_valid(self, form):
        messages.success(self.request, "Employee updated successfully.")
        return super().form_valid(form)


class EmployeeDeleteView(DeleteView):
    model = Employee
    template_name = "Employees/employee_confirm_delete.html"
    success_url = reverse_lazy("employee_list")

    def form_valid(self, form):
        messages.success(self.request, "Employee deleted successfully.")
        return super().form_valid(form)
