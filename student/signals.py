from django.contrib.auth.models import User
from django.contrib.auth.signals import user_logged_in,user_logged_out,user_login_failed
from django.dispatch import  receiver

@receiver(user_logged_in,sender=User)
def login_success(sender,request,user,**kwargs):
    print("------------------------")
    print('Signal received ')
    print("Sender ",sender)
    print("Request ",request)
    print("User ",user)
    print("User password ",user.password)
