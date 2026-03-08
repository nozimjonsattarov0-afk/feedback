from django.urls import path
from .views import post_list , home , feedback_form

urlpatterns = [
    path('',home,name='home'),
    path('feedback/', feedback_form, name='feedback_form'),
    path('<str:slug>/', post_list, name='post_list'),

]