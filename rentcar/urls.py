from django.urls import path
from . import views 


urlpatterns = [
    path('', views.all, name='home'),
    path('add/', views.add_costumer, name='add'),
    path('update/<int:pk>/', views.update_info, name='update'),
    path('delete/<int:pk>/', views.delete_info, name='delete'),
    path('garage/', views.garage, name='cars'),
    path('garage/add/', views.add_to_garage, name='addtogg'),
    path('garage/delete<int:pk>', views.delete_car, name='delete_car')
]




