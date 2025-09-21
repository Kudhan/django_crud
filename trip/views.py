from django.shortcuts import render
from django.views.generic import TemplateView,CreateView
# Create your views here.
from .models import Trip, Note

class HomeView(TemplateView):
    template_name = "trips/index.html"


def trips_list(request):
    trips=Trip.objects.all()
    context={'trips':trips}
    return render(request,'trips/trips_list.html',context)


class TripCreateView(CreateView):
    model=Trip
    success_url='trips_list'
    fields=['city','country','start_date','end_date']
    template_name='trips/trip_form.html'


    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)