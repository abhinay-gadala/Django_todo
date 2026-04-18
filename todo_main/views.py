from django.shortcuts import render
from tod.models import Task

def home(request):
    task = Task.objects.filter(is_completed=False).order_by('-updated_at')
    task_completed = Task.objects.filter(is_completed=True).order_by('-updated_at')
    context = {
        'tasks': task,
        'tasks_completed': task_completed
    }
    
    return render(request, 'home.html', context)