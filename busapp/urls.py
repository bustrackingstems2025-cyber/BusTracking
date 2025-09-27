
from django.urls import path

from busapp.views import *


urlpatterns = [
    path('',LoginView.as_view(),name='Login'),
    # path('Busdriver', DriverView.as_view(),name='Busdriver'),
    path('AdminDash',adminDashView.as_view(),name='AdminDash'),
    path('BusStop',BusStopView.as_view(),name='BusStop'),
    path('UpdateDriver',UpdateDriverView.as_view(),name='updateDriver'),
    path('Owner',OwnerView.as_view(),name='Owner'),
    path('Bus',BusView.as_view(),name='Bus'),
    path('Busdriver',BusdriverView.as_view(),name='Busdriver'),
    path('Busroutes',BusroutesView.as_view(),name='Busroutes'),





]