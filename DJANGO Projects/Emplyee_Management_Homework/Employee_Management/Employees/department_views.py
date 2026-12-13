from django.contrib import messages
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView

from .forms import DepartmentForm
from .models import Department


class DepartmentListView(ListView):
    model = Department
    template_name = "Employees/department_list.html"
    context_object_name = "departments"


class DepartmentCreateView(CreateView):
    model = Department
    form_class = DepartmentForm
    template_name = "Employees/department_form.html"
    success_url = reverse_lazy("department_list")

    def form_valid(self, form):
        messages.success(self.request, "Department added successfully.")
        return super().form_valid(form)


class DepartmentUpdateView(UpdateView):
    model = Department
    form_class = DepartmentForm
    template_name = "Employees/department_form.html"
    success_url = reverse_lazy("department_list")

    def form_valid(self, form):
        messages.success(self.request, "Department updated successfully.")
        return super().form_valid(form)


class DepartmentDeleteView(DeleteView):
    model = Department
    template_name = "Employees/department_confirm_delete.html"
    success_url = reverse_lazy("department_list")

    def form_valid(self, form):
        messages.success(self.request, "Department deleted. Employees assigned to it are also deleted.")
        return super().form_valid(form)
