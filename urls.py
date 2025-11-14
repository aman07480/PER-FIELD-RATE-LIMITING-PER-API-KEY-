from django.urls import path
from .views import DemoAPI

urlpatterns = [
    path("demo/", DemoAPI.as_view()),
]
