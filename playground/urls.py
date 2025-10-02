from django.urls import path
from . import views

# URLConf
urlpatterns=[
    path('',views.playGroundHome),
    path('hello/',views.say_hello,{'is_available':'true'})

]