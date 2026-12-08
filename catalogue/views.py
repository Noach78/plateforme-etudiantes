from django.shortcuts import render
from django.utils import timezone

from .models import Event

# Create your views here.
def home(request):
    return render(request, "catalogue/home.html")


def about(request):
    return render(request, "catalogue/about.html")


def events(request):
    upcoming_events = Event.objects.filter(date__gte=timezone.now()).order_by("date")
    return render(request, "catalogue/events.html", {"events": upcoming_events})
