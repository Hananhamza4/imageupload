from django.urls import path
from . import views

urlpatterns = [
    path('uploads/',views.upload_image, name='upload_images'),
    path('images/',views.image_list,name='image_list'),
]