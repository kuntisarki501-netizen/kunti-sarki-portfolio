from django.shortcuts import render


def index(request):
    """Render the single-page portfolio."""
    return render(request, 'portfolio/index.html')
