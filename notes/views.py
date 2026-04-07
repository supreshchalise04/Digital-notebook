from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from .models import Note
from .forms import NoteForm

def home(request):
    query = request.GET.get('q', '')
    if query:
        notes = Note.objects.filter(
            Q(title__icontains=query) | Q(content__icontains=query) | Q(category__icontains=query)
        ).order_by('-updated_at')
    else:
        notes = Note.objects.all().order_by('-updated_at')
    return render(request, 'notes/home.html', {'notes': notes, 'query': query})

def add_note(request):
    if request.method == 'POST':
        form = NoteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = NoteForm()
    return render(request, 'notes/add_edit.html', {'form': form, 'title': 'Add Note'})

def edit_note(request, id):
    note = get_object_or_404(Note, id=id)
    if request.method == 'POST':
        form = NoteForm(request.POST, instance=note)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = NoteForm(instance=note)
    return render(request, 'notes/add_edit.html', {'form': form, 'title': 'Edit Note'})

def view_note(request, id):
    note = get_object_or_404(Note, id=id)
    return render(request, 'notes/view_note.html', {'note': note})

def delete_note(request, id):
    note = get_object_or_404(Note, id=id)
    if request.method == 'POST':
        note.delete()
        return redirect('home')
    return render(request, 'notes/delete_confirm.html', {'note': note})
