from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import UserViewSet, auth_check_view

router = DefaultRouter()
router.register(r'users', UserViewSet, basename='user')

urlpatterns = [
    path("api/", include(router.urls)),
    path("auth-check/", auth_check_view),
]
