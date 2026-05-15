from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
import views

urlpatterns = [
    path('', views.media_list, name='media_list'),
    path('upload/', views.upload_view, name='media_upload'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
