from django.shortcuts import render

def landing_page(request):
    """
    Renders the main CareerPilot AI landing page (home.html).
    """
    return render(request, "home.html")
