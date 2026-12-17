from rest_framework import serializers
from .models import Book, Loan, Member


class BookSerializer(serializers.ModelSerializer):
    available_copies = serializers.ReadOnlyField()

    class Meta:
        model = Book
        fields = ["id", "title", "author", "isbn", "published_year",
                  "total_copies", "available_copies"]


class MemberSerializer(serializers.ModelSerializer):
    class Meta:
        model = Member
        fields = "__all__"


class LoanSerializer(serializers.ModelSerializer):
    book_title = serializers.CharField(source="book.title", read_only=True)
    member_name = serializers.CharField(source="member.full_name", read_only=True)

    class Meta:
        model = Loan
        fields = ["id", "book", "book_title", "member", "member_name",
                  "issued_at", "returned_at"]
        read_only_fields = ["issued_at", "returned_at"]

    def validate(self, attrs):
        book = attrs.get("book", getattr(self.instance, "book", None))
        if book and book.available_copies <= 0 and self.instance is None:
            raise serializers.ValidationError(
                {"book": "No copies of this book are currently available."}
            )
        return attrs
