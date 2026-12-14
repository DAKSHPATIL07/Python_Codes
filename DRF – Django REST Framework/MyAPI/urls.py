
from django.urls import path

from .views import (
    StudentListCreateAPIView,
    StudentDetailAPIView
)

urlpatterns = [

    # Display all students and insert a new student
    path(
        'students/',
        StudentListCreateAPIView.as_view(),
        name='student-list'
    ),

    # Display, update and delete an individual student
    path(
        'students/<int:pk>/',
        StudentDetailAPIView.as_view(),
        name='student-detail'
    ),

]

