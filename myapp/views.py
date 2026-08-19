# myapp/views.py
from django.shortcuts import render
from .models import Game

def home_view(request):
    query = request.GET.get('q', '').strip()  # Grab the search query
    results = None
    searched = False

    if query:
        searched = True
        # Filter games where the title contains the search query (case-insensitive)
        results = Game.objects.filter(title__icontains=query)

    context = {
        'query': query,
        'results': results,
        'searched': searched,
    }

    # MUST be aligned with 'def home_view', not inside 'if query:'
    return render(request, 'myapp/index.html', context)