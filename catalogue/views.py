from django.shortcuts import get_object_or_404, render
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


def event_detail(request, pk):
    event = get_object_or_404(Event, pk=pk)
    return render(request, "catalogue/event_detail.html", {"event": event})
