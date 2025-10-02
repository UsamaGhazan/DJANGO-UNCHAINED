from django.urls import path
from . import views
# URLConf
urlpatterns=[
    path('getAllStudents',views.all_students),
]