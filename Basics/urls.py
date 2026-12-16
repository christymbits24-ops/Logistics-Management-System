from django.urls import path,include
from Basics import views
urlpatterns = [
     path('add/',views.add,name="add"),
     path('find/',views.find,name="largest"),
     path('find/',views.find,name="largest3num"),
     

]




    