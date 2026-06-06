from django.shortcuts import render
from django.http import JsonResponse
from .models import Employee
from .serializers import EmployeeSerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

# Create your views here.
@api_view(['GET'])
def emp_all(request):
    records = Employee.objects.all()
    serializer = EmployeeSerializer(records, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def emp_one(request,id):
    record=Employee.objects.get(id=id)
    serializer=EmployeeSerializer(record)
    return Response(serializer.data) 
 