from django.shortcuts import render, redirect
from .forms import ResumeForm
from .models import Resume

def home(request):
    if request.method == 'POST':
        form = ResumeForm(request.POST)
        if form.is_valid():
            resume = form.save()
            return redirect('resume', id=resume.id)
    else:
        form = ResumeForm()
    return render(request, 'form.html', {'form': form})

def resume_view(request, id):
    resume = Resume.objects.get(id=id)
    return render(request, 'resume.html', {'resume': resume})