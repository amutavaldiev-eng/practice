from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from .models import *
from .serializer import *


class DeptListCreateView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        depts = Dept.objects.filter(shop=request.user)
        serializer = DeptSerializer(depts, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = DeptSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(shop=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class DeptUpdateDeleteView(APIView):
    permission_classes = [IsAuthenticated]
    def put(self, request, pk):
        dept = Dept.objects.filter(id=pk,shop=request.user).first()
        if dept is None:
            return Response({"error":"Dept not found"},status=status.HTTP_404_NOT_FOUND)
        serializer = DeptSerializer(dept,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        dept = Dept.objects.filter(id=pk,shop=request.user).first()
        if dept is None:
            return Response({"error":"Dept not found"},status=status.HTTP_404_NOT_FOUND)
        dept.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
