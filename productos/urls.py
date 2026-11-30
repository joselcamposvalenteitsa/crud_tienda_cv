from django.urls import path
from productos import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.producto_list, name='producto_list'),
    path('new/', views.create_producto, name='create_producto'),
    path('delete/<int:pk>/',views.delete_producto, name='delete_producto'),
    path('edit/<int:pk>/',views.update_producto, name='update_producto'),
    path('pdf/', views.generar_pdf_producto, name='generar_pdf_producto'),

    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', views.logout_view, name= 'logout'),
    path('register/', views.register, name='register'),
]