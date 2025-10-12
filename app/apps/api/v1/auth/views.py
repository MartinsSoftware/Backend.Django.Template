from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from drf_spectacular.utils import extend_schema_view, extend_schema
from rest_framework_tracking.mixins import LoggingMixin


@extend_schema_view(
    post=extend_schema(
        tags=["V1 - Auth"],
        summary="User login with email and password",
    )
)
class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = TokenObtainPairSerializer


@extend_schema_view(
    post=extend_schema(
        tags=["V1 - Auth"],
        summary="User refresh token",
    )
)
class CustomTokenRefreshView(TokenRefreshView):
    pass
