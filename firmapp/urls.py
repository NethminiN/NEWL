from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('funding/', views.funding, name='funding'),
    path('member/<int:member_id>/', views.member_history, name='member_history'),
]