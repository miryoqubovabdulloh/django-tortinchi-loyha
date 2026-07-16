from django.contrib import admin
from django.urls import path
from user.views import user_list,login_list,register_list

urlpatterns = [
    path('', user_list, name='user_list'),
    path('register/', register_list, name='register_list'),
    path('login/', login_list, name='login_list'),
    path('admin/', admin.site.urls),
]
