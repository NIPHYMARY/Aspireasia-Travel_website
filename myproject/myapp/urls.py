from django.urls import path
from . import views

urlpatterns = [
    path('index/', views.index,name='index'),
    path('about/',views.about,name='about'),
    path('services/',views.services,name='services'),
    path('destination/',views.destination,name='destination'),
    path('wedding/',views.wedding,name='wedding'),
    path('contact/',views.contact,name='contact'),
        


]
