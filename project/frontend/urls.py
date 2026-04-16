from django.urls import path
from .views import home, vendors_page

app_name = 'frontend'
urlpatterns = [
    path('', home, name='home'),
    path("vendors/", vendors_page, name="vendors"),
    
]