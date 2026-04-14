from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Room

class RoomList(APIView):
    def get(self, request):
        rooms = Room.objects.all().values()
        return Response(rooms)