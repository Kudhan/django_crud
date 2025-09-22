from django.urls import path
from .views import (
    HomeView,
    trips_list,
    TripCreateView,
    TripDetailView,
    TripUpdateView,
    TripDeleteView,
    NoteCreateView,
    NoteDetailView,
    NoteUpdateView,
    NoteDeleteView,
)

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('dashboard/', trips_list, name='dashboard'),
    path('dashboard/trip/create', TripCreateView.as_view(), name='trip_create'),
    path('dashboard/trip/<int:pk>/', TripDetailView.as_view(), name='trip_detail'),
    path('dashboard/trip/<int:pk>',TripUpdateView.as_view(),name='trip_update'),
    path('dashboard/trip/<int:pk>/delete/', TripDeleteView.as_view(), name='trip_delete'),

    # ✅ Corrected add_note URL
    path('trip/<int:trip_id>/add-note/', NoteCreateView.as_view(), name='add_note'),

    path('dashboard/note/<int:pk>/edit/', NoteUpdateView.as_view(), name='note_update'),
    path('dashboard/note/<int:pk>/delete/', NoteDeleteView.as_view(), name='note_delete'),

    # optional: view note details
    path('dashboard/note/<int:pk>/', NoteDetailView.as_view(), name='note_detail'),
]
