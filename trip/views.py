from django.shortcuts import render
from django.views.generic import TemplateView, CreateView, DetailView,UpdateView,DeleteView
from django.urls import reverse
from .models import Trip, Note


class HomeView(TemplateView):
    template_name = "trips/index.html"


def trips_list(request):
    trips = Trip.objects.all()
    context = {'trips': trips}
    return render(request, 'trips/trips_list.html', context)


class TripCreateView(CreateView):
    model = Trip
    fields = ['city', 'country', 'start_date', 'end_date']
    template_name = 'trips/trip_form.html'
    success_url = '/dashboard/'

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


class TripDetailView(DetailView):
    model = Trip
    template_name = "trips/trip_detail.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        trip = context['object']
        context['notes'] = trip.notes.all()
        return context
    
class TripUpdateView(UpdateView):
    model=Trip
    fields="__all__"
    template_name = 'trips/trip_form.html'
    def get_success_url(self):
        return reverse('dashboard')


class NoteCreateView(CreateView):
    model = Note
    fields = ['name', 'description', 'type', 'img', 'rating']
    template_name = 'trips/note_form.html'

    def form_valid(self, form):
        trip_id = self.kwargs['trip_id']
        form.instance.trip = Trip.objects.get(pk=trip_id)
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('trip_detail', kwargs={'pk': self.kwargs['trip_id']})
    
class TripDeleteView(DeleteView):
    model = Trip
    template_name = "trips/trip_confirm_delete.html"

    def get_success_url(self):
        return reverse('dashboard')



class NoteUpdateView(UpdateView):
    model = Note
    fields = ['name', 'description', 'type', 'img', 'rating']
    template_name = 'trips/note_form.html'

    def get_success_url(self):
        return reverse('trip_detail', kwargs={'pk': self.object.trip.pk})


class NoteDetailView(DetailView):
    model = Note
    template_name = "trips/note_detail.html"


class NoteDeleteView(DeleteView):
    model = Note
    template_name = "trips/note_confirm_delete.html"

    def get_success_url(self):
        return reverse('trip_detail', kwargs={'pk': self.object.trip.pk})