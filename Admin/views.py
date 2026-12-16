from django.shortcuts import render,redirect
from Admin.models import *
from Guest.models import *
from User.models import *
# Create your views here.
def district(request):
    data=tbl_district.objects.all()
    stateData=tbl_state.objects.all()
    countryData=tbl_country.objects.all()
    if request.method=="POST":
         cit=tbl_country.objects.get(id=request.POST.get('sel_country'))
         sis=tbl_state.objects.get(id=request.POST.get('sel_state'))
         tbl_district.objects.create(district_name=request.POST.get("txt_dst"),state=sis)
         return redirect("Admin:District")
    else:
        return render(request,'Admin/District.html',{"District":data,"stateData":stateData,"countryData":countryData})

def Deletedistrict(request,did):
       tbl_district.objects.get(id=did).delete()
       return redirect("Admin:District")





def place(request):
    data=tbl_place.objects.all()
    districtData=tbl_district.objects.all()
    stateData=tbl_state.objects.all()
    countryData=tbl_country.objects.all()
    if request.method=="POST":
         cit=tbl_country.objects.get(id=request.POST.get('sel_country'))
         sis=tbl_state.objects.get(id=request.POST.get('sel_state'))
         dis=tbl_district.objects.get(id=request.POST.get('sel_district'))
         tbl_place.objects.create(place_name=request.POST.get("txt_plc"),district=dis)
         return redirect("Admin:place")
    else:
        return render(request,'Admin/Place.html/',{"Place":data,"districtData":districtData,"stateData":stateData,"countryData":countryData})


def Deleteplace(request,did):
        tbl_place.objects.get(id=did).delete()
        return redirect("Admin:place")





def brand(request):
    data=tbl_brand.objects.all()
    if request.method=="POST":
        tbl_brand.objects.create(brand_name =request.POST.get("txt_brd"))
        return redirect("Admin:Brand")
    else:    
        return render(request,'Admin/Brand.html',{"Brand":data})



def Deletebrand(request,did):
       tbl_brand.objects.get(id=did).delete()
       return redirect("Admin:Brand")









def category(request):
    data=tbl_category.objects.all()
    if request.method=="POST":
        tbl_category.objects.create(category_name=request.POST.get("txt_cgy"))
        return redirect("Admin:Category")
    else:    
        return render(request,'Admin/Category.html',{"Category":data})


def Deletecategory(request,did):
        tbl_category.objects.get(id=did).delete()
        return redirect("Admin:Category")


def editcategory(request,cgy):
    data=tbl_category.objects.all()
    editdata=tbl_category.objects.get(id=cgy)
    if request.method=="POST":
        editdata.category_name=request.POST.get("txt_cgy")
        editdata.category=tbl_category.objects.get(id=request.POST.get("sel_category"))
        editdata.save()
        return redirect('Admin:Category')
    else:
        return render(request,'Admin/Category.html',{"edit":editdata})


def SubCategory(request):
    data= tbl_SubCategory.objects.all()
    categoryData=tbl_category.objects.all()
    if request.method=="POST":
        cat=tbl_category.objects.get(id=request.POST.get('sel_category'))
        tbl_SubCategory.objects.create(SubCategory_name=request.POST.get("txt_sub"),Category=cat)
        return redirect("Admin:SubCategory")
    else:
        return render(request,'Admin/SubCategory.html/',{"SubCategory":data,"categoryData":categoryData})


def DeleteSubCategory(request,did):
       tbl_SubCategory.objects.get(id=did).delete()
       return redirect("Admin:SubCategory")



def editsubcategory(request,sbgy):
    categoryData=tbl_category.objects.all()
    editdata=tbl_SubCategory.objects.get(id=sbgy)
    if request.method=="POST":
        editdata.SubCategory_name=request.POST.get("txt_sub")
        editdata.Category=tbl_category.objects.get(id=request.POST.get("sel_category"))
        editdata.save()
        return redirect('Admin:SubCategory')
    else:
        return render(request,'Admin/SubCategory.html',{"edit":editdata,'categoryData':categoryData})


def adminreg(request):
    data=tbl_adminreg.objects.all()
    if request.method=="POST":
        tbl_adminreg.objects.create(adminreg_name=request.POST.get("txt_name"),adminreg_email=request.POST.get("txt_eml"),adminreg_password=request.POST.get("txt_psd"))
        return  redirect("Admin:AdminRegistration")
    else:
        return render(request,'Admin/AdminRegistration.html',{"adminreg":data})

def DeleteAdminreg(request,did):
    tbl_adminreg.objects.get(id=did).delete()
    return redirect("Admin:AdminRegistration")



def Type(request):
    data=tbl_type.objects.all()
    if request.method=="POST":
        tbl_type.objects.create(type_name=request.POST.get("txt_typ"))
        return redirect("Admin:Type")
    else:    
        return render(request,'Admin/Type.html',{"Type":data})


def Deletetype(request,did):
       tbl_type.objects.get(id=did).delete()
       return redirect("Admin:Type")





def Travel(request):
    data=tbl_traveltype.objects.all()
    if request.method=="POST":
        tbl_traveltype.objects.create(type_name=request.POST.get("txt_name"))
        return redirect("Admin:travel")
    else:
        return render(request,'Admin/TravelType.html',{"travel":data})

def Deletetravel(request,tid):
       tbl_traveltype.objects.get(id=tid).delete()
       return redirect("Admin:travel")



def edittravel(request,trid):
    data=tbl_traveltype.objects.all()
    editdata=tbl_traveltype.objects.get(id=trid)
    if request.method=="POST":
        editdata.type_name=request.POST.get("txt_name")
       
        editdata.save()
        return redirect('Admin:travel')
    else:
        return render(request,'Admin/TravelType.html',{"edit":editdata,})




def home(request):
        return render(request,'Admin/Homepage.html')


def login(request):
    return render(request,'Admin/Login.html')        





def country(request):
    data= tbl_country.objects.all()
    if request.method=="POST":
        countrycount=tbl_country.objects.filter(country_name=request.POST.get("txt_cnty")).count()
        if countrycount > 0:
            return render(request,'Admin/Country.html',{'msg':"Already exist"})
        else:
            tbl_country.objects.create(country_name=request.POST.get("txt_cnty"))     
            return render(request,"Admin/Country.html",{'msg':"Added succesfully"})
    else:
        print(data)
        return render(request,'Admin/Country.html',{"country":data})

def Deletecountry(request,dic):
        tbl_country.objects.get(id=dic).delete()
        return redirect("Admin:country")


def editcountry(request,eic):
    editdata= tbl_country.objects.get(id=eic)
    if request.method=="POST":
        editdata.country_name=request.POST.get("txt_cnty")
        editdata.save()
        return redirect('Admin:country')
    else:
        return render(request,"Admin/Country.html",{"edit":editdata})






def state(request):
    data=tbl_state.objects.all()
    countryData=tbl_country.objects.all()
    if request.method=="POST":
        dis=tbl_country.objects.get(id=request.POST.get('sel_country'))
        tbl_state.objects.create(state_name=request.POST.get("txt_sst"),country=dis)
        return redirect("Admin:state")
    else:
        return render(request,'Admin/State.html/',{"state":data,"countryData":countryData})


def Deletestate(request,dis):
        tbl_state.objects.get(id=dis).delete()
        return redirect("Admin:state")


def editstate(request,est):
    countryData=tbl_country.objects.all()
    editdata=tbl_state.objects.get(id=est)
    if request.method=="POST":
        editdata.state_name=request.POST.get("txt_sst")
        editdata.country=tbl_country.objects.get(id=request.POST.get("sel_country"))
        editdata.save()
        return redirect('Admin:state')
    else:
        return render(request,"Admin/State.html",{"edit":editdata,'countryData':countryData})


def ajaxstate(request):
    dss=tbl_country.objects.get(id=request.GET.get('did'))
    state=tbl_state.objects.filter(country=dss)
    print(state)
    return render(request,'Admin/Ajaxstate.html',{'state':state})     





def ajaxdistrict(request):
    dss=tbl_state.objects.get(id=request.GET.get('sid'))
    district=tbl_district.objects.filter(state=dss)
    print(district)
    return render(request,'Admin/Ajaxdistrict.html',{'district':district})     




def verifyagency(request):
    agency=tbl_agency.objects.filter(agency_status=0)
    accept=tbl_agency.objects.filter(agency_status=1)
    reject=tbl_agency.objects.filter(agency_status=2)
    return render(request,'Admin/Viewagencylist.html',{"agency":agency,"accept":accept,"reject":reject})




def acceptagency(request,aid):
    data=tbl_agency.objects.get(id=aid)    
    data.agency_status=1
    data.save()
    return redirect('Admin:verifyagency')


def rejectagency(request,rid):
    data=tbl_agency.objects.get(id=rid)    
    data.agency_status=2
    data.save()
    return redirect('Admin:verifyagency')






def verifiywarehouse(request):
    warehouse=tbl_warehouse.objects.filter(warehouse_status=0)
    accepted=tbl_warehouse.objects.filter(warehouse_status=1)
    rejected=tbl_warehouse.objects.filter(warehouse_status=2)
    return render(request,'Admin/Verifywarehouse.html',{"warehouse":warehouse,"accepted":accepted,"rejected":rejected})




def acceptedwarehouse(request,waid):
    data=tbl_warehouse.objects.get(id=waid)    
    data.warehouse_status=1
    data.save()
    return redirect('Admin:verifiywarehouse')


def rejectedwarehouse(request,wrid):
    data=tbl_warehouse.objects.get(id=wrid)    
    data.warehouse_status=2
    data.save()
    return redirect('Admin:verifiywarehouse')



def viewcomplaint(request):
    data=tbl_complaint.objects.filter(complaint_status=0)
    return render(request,"Admin/Viewcomplaint.html",{"user":data})




def reply(request,cid):
    data=tbl_complaint.objects.get(id=cid)
    if request.method=="POST":
        data.complaint_replay=request.POST.get("txt_reply")
        data.complaint_status=1
        data.save()
        return redirect('Admin:viewcomplaint')
    else:
         return render(request,"Admin/Reply.html",{"reply":data})





def  repliedcomplaint(request):
    data=tbl_complaint.objects.filter(complaint_status=1)
    return render(request,"Admin/Repliedcomplaint.html",{"repliedcomplaint":data})



def feedback(request):
    data=tbl_feedback.objects.all()
    if request.method=="POST":
     return redirect('Admin:viewfeedback')
    else:
     return render(request,"Admin/Viewfeedback.html",{"feedback":data})



        

def viewinsurance(request):
    data=tbl_insurance.objects.all()
    return render(request,"Admin/Verifyinsurance.html",{"insurance":data})




def addamount(request,iid):
    data=tbl_insurance.objects.get(id=iid)
    if request.method=="POST":
        data.insurance_amount=request.POST.get("txt_amt")
        data.save()
        return redirect('Admin:viewinsurance')
    else:
         return render(request,"Admin/Amount.html",{"data":data})


