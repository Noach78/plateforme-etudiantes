from django.test import TestCase
from django.urls import reverse

from .models import Category, Event, Organizer


class EventDetailViewTests(TestCase):
    def setUp(self):
        category = Category.objects.create(name="Atelier")
        organizer = Organizer.objects.create(name="Association étudiante")
        self.event = Event.objects.create(
            title="Atelier Django",
            description="Une initiation à Django.\nUne seconde ligne.",
            date="2027-01-15T14:30:00+01:00",
            location="Campus",
            capacity=25,
            category=category,
            organizer=organizer,
        )

    def test_displays_event_details_and_link_back_to_list(self):
        response = self.client.get(
            reverse("event_detail", args=[self.event.pk])
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.event.title)
        self.assertContains(
            response, "Une initiation à Django.<br>Une seconde ligne."
        )
        self.assertContains(response, "15/01/2027 à 14:30")
        self.assertContains(response, self.event.location)
        self.assertContains(response, self.event.category.name)
        self.assertContains(response, self.event.organizer.name)
        self.assertContains(response, "25")
        self.assertContains(response, reverse("events"))

    def test_returns_not_found_for_unknown_event(self):
        response = self.client.get(reverse("event_detail", args=[999]))

        self.assertEqual(response.status_code, 404)
