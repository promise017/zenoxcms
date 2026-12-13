from django.db.models import F
from rest_framework import filters, viewsets

from .models import Course
from .serializers import CourseDetailSerializer, CourseListSerializer


class CourseViewSet(viewsets.ReadOnlyModelViewSet):
    lookup_field = "slug"
    filter_backends = [filters.OrderingFilter]
    ordering_fields = ["price", "start_date", "title"]

    def get_serializer_class(self):
        if self.action == "retrieve":
            return CourseDetailSerializer
        return CourseListSerializer

    def get_queryset(self):
        qs = Course.objects.filter(published=True).prefetch_related("plans")

        if self.action == "retrieve":
            qs = qs.prefetch_related("curriculum", "skills", "audiences", "outcomes", "faqs")

        qs = qs.order_by(F("start_date").asc(nulls_last=True), "-id")

        program = self.request.query_params.get("program")
        if program:
            qs = qs.filter(program=program)

        if self.request.query_params.get("featured") == "true":
            qs = qs.filter(featured=True)

        return qs