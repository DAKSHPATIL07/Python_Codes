from django.utils import timezone
from rest_framework import generics, status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Book, Loan, Member
from .serializers import BookSerializer, LoanSerializer, MemberSerializer


class BookListCreateAPIView(generics.ListCreateAPIView):
    queryset = Book.objects.all().order_by("id")
    serializer_class = BookSerializer


class BookDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer


class MemberListCreateAPIView(generics.ListCreateAPIView):
    queryset = Member.objects.all().order_by("id")
    serializer_class = MemberSerializer


class MemberDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Member.objects.all()
    serializer_class = MemberSerializer


class LoanListCreateAPIView(generics.ListCreateAPIView):
    queryset = Loan.objects.select_related("book", "member").all().order_by("-issued_at")
    serializer_class = LoanSerializer


class LoanDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Loan.objects.select_related("book", "member").all()
    serializer_class = LoanSerializer


@api_view(["POST"])
def return_loan(request, pk):
    try:
        loan = Loan.objects.get(pk=pk)
    except Loan.DoesNotExist:
        return Response({"detail": "Loan not found."}, status=status.HTTP_404_NOT_FOUND)

    if loan.returned_at is not None:
        return Response({"detail": "This book has already been returned."},
                        status=status.HTTP_400_BAD_REQUEST)

    loan.returned_at = timezone.now()
    loan.save(update_fields=["returned_at"])
    return Response(LoanSerializer(loan).data, status=status.HTTP_200_OK)
