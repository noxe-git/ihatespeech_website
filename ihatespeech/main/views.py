from . models import Track, Event, GalleryImage, MerchItem
from django.shortcuts import render
# Create your views here.




def index(request):
    featured_tracks = Track.objects.filter(is_featured=True)[:3]
    upcoming_events = Event.objects.filter(is_past=False)[:4]
    gallery_images = GalleryImage.objects.filter(is_visible=True)[:6]
    
    context = {
        'featured_tracks': featured_tracks,
        'upcoming_events': upcoming_events,
        'gallery_images': gallery_images,
    }
    return render(request, "main/index.html", context)

def track_list(request):
    tracks = Track.objects.all()
    return render(request, "main/track_list.html", {'tracks': tracks})

def events_list(request):
    events = Event.objects.filter(is_past=False)
    return render(request, 'main/events.html', {'events': events})


def merch_list(request):
    merch_items = MerchItem.objects.filter(is_available=True)
    return render(request, 'main/merch.html', {'merch':  merch_items})