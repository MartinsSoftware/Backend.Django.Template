from django.urls import path, include

urlpatterns = [
    path("auth/", include("app.apps.api.v1.auth.urls")),
]
