from django.urls import path
from . import views

urlpatterns = [
    path(route='',view=views.index,name='index'),
    path(route='date',views=views.get_date,name='date')
    # class the index function from views.py inside firstapp/
]