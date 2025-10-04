from django.urls import path
from . import views

app_name = "out_let"   # optional, helpful if you namespace URLs later

urlpatterns = [
    path("", views.home, name="home"),
]
