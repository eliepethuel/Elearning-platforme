from django.urls import path
from website.views.website_views import home

urlpatterns = [
    path('', home, name='home'),

]