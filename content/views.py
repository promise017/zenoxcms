from rest_framework import mixins, viewsets

from .models import TeamMember
from .serializers import TeamMemberSerializer


class TeamMemberViewSet(mixins.ListModelMixin, viewsets.GenericViewSet):
    serializer_class = TeamMemberSerializer
    queryset = TeamMember.objects.filter(published=True)