from django.urls import path,include
from . import views

urlpatterns = [
    path('', views.index, name='index'), 
    path('sobre', views.sobre, name='sobre'),
    path('desenvolvedores', views.dev, name='dev'),
    path('excluir-dev/<int:id_dev>', views.excluirDev, name='excluirDev')
]
