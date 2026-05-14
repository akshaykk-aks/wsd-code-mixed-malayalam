
from django.contrib import admin
from django.urls import path, include

from myapp import views

urlpatterns = [
    path('pred',views.pred),
    path('pred_post',views.pred_post),
    path('login_get',views.login_get),
    path('login_post',views.login_post),
    path('register_get',views.register_get),
    path('register_post',views.register_post),

]
