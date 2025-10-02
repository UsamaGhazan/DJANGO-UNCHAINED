from django.http import HttpResponse
from django.shortcuts import render
from student.models import Profile
# Create your views here.
def all_students(req):
    students=Profile.objects.all()
    print(students)
    return HttpResponse('Students Home')


