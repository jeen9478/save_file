from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('add/', views.add_document, name='add_document'),
    path('doc/<int:pk>/', views.view_document, name='view_document'),
    path('doc/<int:pk>/download/', views.download_document, name='download_document'),
    path('doc/<int:pk>/delete/', views.delete_document, name='delete_document'),
]
