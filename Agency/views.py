from django.shortcuts import render, redirect
from  Agency.models import *
from  Guest.models  import *
from  User.models import *
app_name="Agency"
# Create your views here.
  

def profile(request):
    agency=tbl_agency.objects.get(id=request.session['aaid'])
    return render(request,'Agency/Myprofile.html',{'agency':agency})


def home(request):
    return render(request,'Agency/Homepage.html')


def editProfile(request):
    editdata=tbl_agency.objects.get(id=request.session['aaid'])
    if request.method=="POST":
        editdata.agency_name=request.POST.get("txt_agname")
        editdata.agency_email=request.POST.get("txt_agemail")
        editdata.agency_password=request.POST.get("txt_agpassword")
        editdata.agency_contact=request.POST.get("txt_agcontact")
        editdata.save()
        return redirect('Agency:myprofile')
    else:
        return render(request,"Agency/Editprofile.html",{"edit":editdata})    





def changepassword(request):
    agency=tbl_agency.objects.get(id=request.session['aaid'])    
    DBpassword=agency.agency_password  
    if request.method=="POST": 
        old_password=request.POST.get('txt_old')
        new_password=request.POST.get('txt_nw')
        confirm_password=request.POST.get('txt_cfm')


        if  DBpassword==old_password:
            if  new_password==confirm_password:
                agency.agency_password=confirm_password
                agency.save()
                return render(request,"Agency/Changepassword.html",{'msg':'Updated'})
            else:
                return render(request,"Agency/Changepassword.html",{'msg':'invalid'})
        else:
            return render(request,"Agency/Changepassword.html",{'msg':'incorrect password'})
    else:
        return render (request,"Agency/Changepassword.html") 







def verifypackagehead(request):
    packagehead=tbl_packagehead.objects.filter(agency=request.session['aaid'])
    return render(request,'Agency/Verifypackagehead.html',{"package":packagehead})




def acceptpackagehead(request,paid):
    data=tbl_packagehead.objects.get(id=paid)    
    data.packagehead_status=1
    data.save()
    return redirect('Agency:verifiypackagehead')


def rejectpackagehead(request,prid):
    data=tbl_packagehead.objects.get(id=prid)    
    data.packagehead_status=2
    data.save()
    return redirect('Agency:verifiypackagehead')



def viewitems(request,pid):
    data=tbl_packageitem.objects.filter(package=pid)
    return render(request,'Agency/Viewpackageheaditems.html',{"items":data})



def shippackagehead(request,psid):
    data=tbl_packagehead.objects.get(id=psid)    
    data.packagehead_status=3
    data.save()
    return redirect('Agency:verifiypackagehead')



def arrivepackagehead(request,psaid):
    data=tbl_packagehead.objects.get(id=psaid)    
    data.packagehead_status=4
    data.save()
    return redirect('Agency:verifiypackagehead')

def deliveredpackagehead(request,psdid):
    data=tbl_packagehead.objects.get(id=psdid)    
    data.packagehead_status=5
    data.save()
    return redirect('Agency:verifiypackagehead')
