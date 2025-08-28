from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .forms import CustomUserCreationForm, DataUploadForm
import pandas as pd

def home(request):
    return render(request, 'home.html')

def signup(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            #login(request, user)
            return redirect('upload_csv')
    else:
        form = CustomUserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})

@login_required
def upload_csv(request):
    data_preview = None
    if request.method == 'POST':
        form = DataUploadForm(request.POST, request.FILES)
        if form.is_valid():
            upload = form.save(commit=False)
            upload.user = request.user  # now assigns user properly
            upload.save()

            df = pd.read_csv(upload.file.path)
            data_preview = df.head().to_html(classes='table table-striped table-sm')
    else:
        form = DataUploadForm()
    return render(request, 'upload_csv.html', {'form': form, 'data_preview': data_preview})
