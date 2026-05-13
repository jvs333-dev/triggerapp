from django.shortcuts import render
from django.http import JsonResponse
import os

def index(request):
    return render(request, 'index.html')

def trigger(request):
    if request.method == 'POST':
        # Voer hier je opdracht uit
        os.system('echo trigger!')
        return JsonResponse({'status': 'ok'})
    return JsonResponse({'status': 'error'}, status=405)

def manifest(request):
    base_url = request.build_absolute_uri('/').rstrip('/')
    data = {
        "name": "Trigger App",
        "short_name": "Trigger",
        "start_url": base_url + "/",
        "scope": base_url + "/",
        "display": "standalone",
        "background_color": "#ffffff",
        "theme_color": "#ffffff",
        "icons": [
            {
                "src": base_url + "/static/icon-192.png",
                "sizes": "192x192",
                "type": "image/png",
                "purpose": "any"
            },
            {
                "src": base_url + "/static/icon-192.png",
                "sizes": "192x192",
                "type": "image/png",
                "purpose": "maskable"
            }
        ]
    }
    return JsonResponse(data)