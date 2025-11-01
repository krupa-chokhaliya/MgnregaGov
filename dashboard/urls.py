from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('district/<int:district_id>/', views.DistrictDashboardView.as_view(), name='district_dashboard'),
    path('api/districts/', views.get_districts, name='get_districts'),
    path('api/location/', views.get_location, name='get_location'),
]
