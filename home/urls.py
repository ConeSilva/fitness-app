from django.urls import path
from . import views

urlpatterns = [
    path('', views.set_group_view, name='set_group'),
]