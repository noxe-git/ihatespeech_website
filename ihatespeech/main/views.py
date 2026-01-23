from . models import Track, GalleryImage, MerchItem
from django.shortcuts import render
# Create your views here.




def index(request):
    featured_tracks = Track.objects.filter(is_featured=True)[:3]
    gallery_images = GalleryImage.objects.filter(is_visible=True)[:6]
    
    context = {
        'featured_tracks': featured_tracks,
        'gallery_images': gallery_images,
    }
    return render(request, "main/index.html", context)

def track_list(request):
    tracks = Track.objects.all()
    return render(request, "main/track_list.html", {'tracks': tracks})



def merch_list(request):
    merch_items = MerchItem.objects.filter(is_available=True)
    return render(request, 'main/merch.html', {'merch':  merch_items})