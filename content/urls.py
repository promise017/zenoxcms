from rest_framework.routers import SimpleRouter

from .views import TeamMemberViewSet

router = SimpleRouter()
router.register("team", TeamMemberViewSet, basename="team")

urlpatterns = router.urls