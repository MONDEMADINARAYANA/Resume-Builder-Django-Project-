from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('resume/<int:id>/', views.resume_view, name='resume'),
]