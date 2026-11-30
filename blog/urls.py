from django.urls import path
from . import views

urlpatterns = [
    path('', views.blog_list),
    path('<int:year>/', views.blog_year),
    path('<int:year>/<int:month>/', views.blog_month),
    path('<slug:slug>/', views.blog_detail),
]