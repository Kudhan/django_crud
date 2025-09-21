from django.urls import path
from .views import HomeView,TripCreateView
from .views import trips_list


urlpatterns = [
    path('',HomeView.as_view(),name='home'),
    path('dashboard/',trips_list,name='dashboard'),
    path('dashboard/trip/create',TripCreateView.as_view(),name='trip_create' ),

]
