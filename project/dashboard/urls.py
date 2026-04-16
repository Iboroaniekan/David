from django.urls import path
from . import views

app_name = "dashboard"

urlpatterns = [
    path("", views.dashboard, name="home"),
    path("submit/", views.submit_business, name="submit_business"),
    path("edit/<int:pk>/", views.edit_business, name="edit"),

]
