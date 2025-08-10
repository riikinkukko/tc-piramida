from django.urls import path
from .views import *
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('login/', login_view, name='login'),
    path('add_photoset/', add_photoset, name='add_photoset'),
    path('edit_photoset/<int:photoset_id>', edit_photoset, name='edit_photoset'),
    path('', index, name='index'),
    path('block1_edit/', block1_edit, name='block1_edit'),
    path('block2_edit/', block2_edit, name='block2_edit'),
    path('block5_edit/', block5_edit, name='block5_edit'),
    path('main/', main, name='main'),
    path('block4_edit/', block4_edit, name='block4_edit'),
]
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)