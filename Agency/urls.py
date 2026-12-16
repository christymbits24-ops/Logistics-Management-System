from django.urls import path
from Agency import views 
app_name="Agency"
urlpatterns = [
    


path('home/',views.home,name="home"),
path('myprofile/',views.profile,name="myprofile"),
path('editProfile/',views.editProfile,name="editProfile"),
path('changepassword/',views.changepassword,name="changepassword"),


path('verifiypackagehead/',views.verifypackagehead,name="verifiypackagehead"),
path('acceptpackagehead/<int:paid>',views.acceptpackagehead,name="acceptpackagehead"),
path('rejectpackagehead/<int:prid>',views.rejectpackagehead,name="rejectpackagehead"),

path('viewitems/<int:pid>',views.viewitems,name="viewitems"),

path('shippackagehead/<int:psid>',views.shippackagehead,name="shippackagehead"),

path('arrivepackagehead/<int:psaid>',views.arrivepackagehead,name="arrivepackagehead"),
path('deliveredpedpackagehead/<int:psdid>',views.deliveredpackagehead,name="deliveredpackagehead"),






] 