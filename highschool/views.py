from django.shortcuts import render, redirect
from .forms import CardForm

def forms(request):
    if request.method == 'POST':
        form = CardForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('forms')  # or to a success page
    else:
        form = CardForm()
    return render(request, 'highschool/forms.html', {'form': form})