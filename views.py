import os
from django.shortcuts import render, redirect
from django.conf import settings

UPLOAD_DIR = os.path.join(settings.MEDIA_ROOT, 'uploads')
if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR, exist_ok=True)

def upload_view(request):
    if request.method == 'POST' and request.FILES.get('file'):
        f = request.FILES['file']
        dest = os.path.join(UPLOAD_DIR, f.name)
        with open(dest, 'wb') as out:
            for chunk in f.chunks():
                out.write(chunk)
        return redirect('media_list')
    return render(request, 'upload.html')

def media_list(request):
    files = []
    upload_path = os.path.join(settings.MEDIA_ROOT, 'uploads')
    if os.path.exists(upload_path):
        for name in sorted(os.listdir(upload_path), reverse=True):
            files.append({
                'name': name,
                'url': settings.MEDIA_URL + 'uploads/' + name,
            })
    return render(request, 'list.html', {'files': files})
