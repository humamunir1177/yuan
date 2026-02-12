from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response

class TaskView(APIView):
    def get(self, request):
        return Response({"msg": "All tasks"})

    def post(self, request):
        return Response({"msg": "Task created"})
