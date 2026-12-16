from django.urls import path,include
from Admin import views
app_name="Admin"

urlpatterns = [
    path('district/',views.district,name="District"),
    path('Deletedistrict/<int:did>',views.Deletedistrict,name="Deletedistrict"),

    path('place/',views.place,name="place"),
    path('Deleteplace/<int:did>',views.Deleteplace,name="Deleteplace"),


    path('brand/',views.brand,name="Brand"),
    path('Deletebrand/<int:did>',views.Deletebrand,name="Deletebrand"),



    path('category/',views.category,name="Category"),
    path('Deletecategory/<int:did>',views.Deletecategory,name="Deletecategory"),
    path('editcategory/<int:cgy>',views.editcategory,name="editcategory"),


    path('SubCategory/',views.SubCategory,name="SubCategory"),
    path('DeleteSubCategory/<int:did>',views.DeleteSubCategory,name="DeleteSubCategory"),
    path('editsubcategory/<int:sbgy>',views.editsubcategory,name="editsubcategory"),



    path('adminreg/',views.adminreg,name="AdminRegistration"),
    path('deleteAdminreg/<int:did>',views.DeleteAdminreg,name="DeleteAdminreg"),


    path('Type/',views.Type,name="Type"),
    path('Deletetype/<int:did>',views.Deletetype,name="Deletetype"),




    path('Travel/',views.Travel,name="travel"),
    path('Deletetravel/<int:tid>',views.Deletetravel,name="Deletetravel"),
    path('edittravel/<int:trid>',views.edittravel,name="edittravel"),



    path('homepage/',views.home,name="home"),



    path('verifyagency/',views.verifyagency,name="verifyagency"),


    path('country/',views.country,name="country"),
    path('Deletecountry/<int:dic>',views.Deletecountry,name="Deletecountry"),
    path('editcountry/<int:eic>',views.editcountry,name="editcountry"),

   
   
    path('state/',views.state,name="state"),
    path('Deletestate/<int:dis>',views.Deletestate,name="Deletestate"),
    path('editstate/<int:est>',views.editstate,name="editstate"),
   

   path('acceptagency/<int:aid>',views.acceptagency,name="acceptagency"),
   path('rejectagency/<int:rid>',views.rejectagency,name="rejectagency"),






   path('ajaxstate/',views.ajaxstate,name="ajaxstate"),

   path('ajaxdistrict/',views.ajaxdistrict,name="ajaxdistrict"),




   path('verifiywarehouse/',views.verifiywarehouse,name="verifiywarehouse"),
   path('acceptedwarehouse/<int:waid>',views.acceptedwarehouse,name="acceptedwarehouse"),
   path('rejectedwarehouse/<int:wrid>',views.rejectedwarehouse,name="rejectedwarehouse"),



   path('viewcomplaint/',views.viewcomplaint,name="viewcomplaint"),

   path('reply/<int:cid>',views.reply,name="Reply"),
   path('repliedcomplaint/',views.repliedcomplaint,name="repliedcomplaint"),


    path('viewfeedback/',views.feedback,name="viewfeedback"),


    path('viewinsurance/',views.viewinsurance,name="viewinsurance"),
    
    path('amount/<int:iid>',views.addamount,name="amount"),
]
