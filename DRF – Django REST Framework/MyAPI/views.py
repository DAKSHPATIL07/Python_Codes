from rest_framework import generics
from .models import Student
from .serializers import StudentSerializer

# GET API: Display all students
# POST API: Insert a new student

class StudentListCreateAPIView(generics.ListCreateAPIView):

    queryset = Student.objects.all()

    serializer_class = StudentSerializer


# GET API: Display one student
# PUT/PATCH API: Update student
# DELETE API: Delete student

class StudentDetailAPIView(generics.RetrieveUpdateDestroyAPIView):

    queryset = Student.objects.all()

    serializer_class = StudentSerializer

    