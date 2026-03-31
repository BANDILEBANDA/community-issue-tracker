from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('report/', views.report_issue, name='report'),
    path('track/', views.track_issue, name='track'),
    path('dashboard/', views.dashboard, name='dashboard'),
]