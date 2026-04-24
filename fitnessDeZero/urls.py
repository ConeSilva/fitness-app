"""
URL configuration for fitnessDeZero project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
import sys
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from pathlib import Path

# !Debugging
# print("STATICFILES_DIRS:")
# for d in settings.STATICFILES_DIRS:
#     print(d, "exists?", Path(d).exists())

# print("MEDIA_ROOT:", settings.MEDIA_ROOT, "exists?", Path(settings.MEDIA_ROOT).exists())

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('home.urls')),
    path('', include('exercises.urls')),
    path('', include('workout.urls')),
    path('', include('stats.urls')),
    path('', include('settings_app.urls')),
    path('', include('api.urls')),
]

if settings.DEBUG or getattr(sys, "frozen", False):
    urlpatterns += static(
        settings.STATIC_URL,
        document_root=settings.STATICFILES_DIRS[0],
    )
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT,
    )