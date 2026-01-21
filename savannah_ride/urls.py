from django.contrib import admin
from django.urls import path
from profiles.views import create_profile, get_profile

urlpatterns = [
    path('admin/', admin.site.urls),

    # API Endpoints
    path('profile/create', create_profile),
    path('profile/<str:email>' get_profile),
]
