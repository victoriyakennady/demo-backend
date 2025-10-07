from django.shortcuts import render
from rest_framework import generics
from .models import Musician,Student
from .serializers import MusicianSerializer, StudentSerializer
from django.http import HttpResponse
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.permissions import AllowAny,IsAuthenticated
def health_check(request):
    return HttpResponse("App is running!")

# Create your views here.
class MucianCreateView(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Musician.objects.all()
    serializer_class = MusicianSerializer

class MucianDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Musician.objects.all()
    serializer_class = MusicianSerializer


from django.core.exceptions import ObjectDoesNotExist

class StudentApi(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request):
        serializer = StudentSerializer(data=request.data)
        email = request.data.get('email').lower()
        if serializer.is_valid():
            serializer.save(email=email)
            return Response({"status": "Ok", "data": serializer.data}, status=status.HTTP_200_OK)
        return Response(serializer.errors)
    
    def get(self, request, student_id):
        try:
            student_orm = Student.objects.get(id=student_id)
        except Student.DoesNotExist:
            return Response({"Error": "Student Data Not found!"})
        serializer = StudentSerializer(student_orm)
        return Response(serializer.data, status=status.HTTP_202_ACCEPTED)
    
    def put(self, request, student_id):
        try:
            student_orm = Student.objects.get(id=student_id)
        except Student.DoesNotExist:
            return Response({"Error": "Student Data Not found!"})
        serializer = StudentSerializer(student_orm, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
    
    def delete(self, request, student_id):
        try:
            student_orm = Student.objects.get(id=student_id)
        except Student.DoesNotExist:
            return Response({"Error": "Student Data Not found!"})
        student_orm.delete()
        return Response({"success": "Student Data Deleted!"})
    
@api_view(['GET'])
def fetch_all_students(self):
    student_orm = Student.objects.all()
    serializer = StudentSerializer(student_orm, many=True)
    return Response(serializer.data)