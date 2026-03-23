from django.shortcuts import render
from highschool.models import Card

def index(request):
    cards = Card.objects.all().order_by('-created_at')
    return render(request, 'base.html', {'cards': cards})