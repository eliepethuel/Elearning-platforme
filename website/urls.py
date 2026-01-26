from django.urls import path
from website.views.website_views import login

urlpatterns = [
    path('', login, name='login'),

]