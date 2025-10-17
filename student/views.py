from django.http import HttpResponse,JsonResponse
from django.shortcuts import render
from student.models import Profile
from rest_framework import viewsets
# Create your views here.
def all_students(req,student_id):
    students=Profile.objects.all()
    print(students)
    return HttpResponse(f'Students Home. id is {student_id}')
class StudentProfileViewSet(viewsets.ModelViewSet):
    queryset = Profile.objects.all()
