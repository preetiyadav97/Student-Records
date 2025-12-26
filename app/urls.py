from django.urls import path
from . import views 

urlpatterns = [

    path('show/',views.show,name='show'),
    path('',views.table,name='table'),
    path('cr/',views.create,name='create'),
    path('up/<int:pk>',views.update,name='update'),
    path('del/<int:pk>/',views.delete,name='delete'),
]
