from django.urls import path
from . import views

urlpatterns =[
    path('home', views.home, name='home'),
    #path('contacto/', views.contacto, name ='contacto'),
    #path('detalle/', views.detalle , name ='detalle'),
]