from django.contrib import messages
from django.db.models import Q
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from .forms import StudentForm
from .models import Student


class StudentListView(ListView):
    model = Student
    template_name = "Students/student_list.html"
    context_object_name = "students"
    paginate_by = 10

    def get_queryset(self):
        queryset = Student.objects.all()
        search = self.request.GET.get("q", "").strip()
        if search:
            queryset = queryset.filter(
                Q(name__icontains=search) | Q(roll_no__icontains=search)
            )
        return queryset


class StudentDetailView(DetailView):
    model = Student
    template_name = "Students/student_detail.html"
    context_object_name = "student"


class StudentCreateView(CreateView):
    model = Student
    form_class = StudentForm
    template_name = "Students/student_form.html"
    success_url = reverse_lazy("student_list")

    def form_valid(self, form):
        messages.success(self.request, "Student added successfully.")
        return super().form_valid(form)


class StudentUpdateView(UpdateView):
    model = Student
    form_class = StudentForm
    template_name = "Students/student_form.html"
    success_url = reverse_lazy("student_list")

    def form_valid(self, form):
        messages.success(self.request, "Student updated successfully.")
        return super().form_valid(form)


class StudentDeleteView(DeleteView):
    model = Student
    template_name = "Students/student_confirm_delete.html"
    success_url = reverse_lazy("student_list")

    def form_valid(self, form):
        messages.success(self.request, "Student deleted successfully.")
        return super().form_valid(form)
