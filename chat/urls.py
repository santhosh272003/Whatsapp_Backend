from django.urls import path
from .views import RoomList

urlpatterns = [
    path("rooms/", RoomList.as_view()),
]