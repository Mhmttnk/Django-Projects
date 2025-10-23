from django import forms
from django.contrib.auth.forms import AuthenticationForm

class PersonelLoginForm(AuthenticationForm): #AuthenticationForm şablonunu özelleştiriyoruz
    error_messages = {
        'invalid_login':'Kullanıcı Adı veya Şifre Hatalı !',
    }
    