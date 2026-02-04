from django.shortcuts import render, redirect
from django.utils import timezone
from .models import Ticket
from datetime import datetime  # Import the datetime module


def home(request):
    if request.method == 'POST':
        timestamp_str = request.POST.get('timestamp')
        location = request.POST.get('location')
        timestamp = timezone.now(
        ) if not timestamp_str else timezone.make_aware(
            datetime.fromisoformat(timestamp_str))

        Ticket.objects.create(timestamp=timestamp, location=location)
        return redirect('results')

    return render(request, 'home.html')


def results(request):
    tickets = Ticket.objects.all()
    return render(request, 'results.html', {'tickets': tickets})
