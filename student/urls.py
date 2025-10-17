from django.urls import path
from . import views
# URLConf
urlpatterns=[
    path('getAllStudents/<int:student_id>',views.all_students),
]