from django.urls import path
from .views import (
    BookListCreateAPIView,
    BookDetailAPIView,
    MemberListCreateAPIView,
    MemberDetailAPIView,
    LoanListCreateAPIView,
    LoanDetailAPIView,
    return_loan,
)

urlpatterns = [
    path("", BookListCreateAPIView.as_view(), name="api-home-books"),
    path("books/", BookListCreateAPIView.as_view(), name="book-list"),
    path("books/<int:pk>/", BookDetailAPIView.as_view(), name="book-detail"),
    path("members/", MemberListCreateAPIView.as_view(), name="member-list"),
    path("members/<int:pk>/", MemberDetailAPIView.as_view(), name="member-detail"),
    path("loans/", LoanListCreateAPIView.as_view(), name="loan-list"),
    path("loans/<int:pk>/", LoanDetailAPIView.as_view(), name="loan-detail"),
    path("loans/<int:pk>/return/", return_loan, name="loan-return"),
]
