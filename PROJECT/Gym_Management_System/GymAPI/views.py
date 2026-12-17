
from rest_framework import viewsets
from .models import GymMember
from .serializers import GymMemberSerializer


class GymMemberViewSet(viewsets.ModelViewSet):

    # Get all gym members
    queryset = GymMember.objects.all()

    # Convert database data into JSON
    serializer_class = GymMemberSerializer

