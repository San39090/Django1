from django.urls import path
from . import views

urlpatterns = [ # Define URL patterns for the members app
    path('members/', views.members, name='members'),
    path('members/details/<int:id>',views.details, name='details'),
    path('',views.main, name='main'),
    path('testing',views.testing, name='testing'),
]