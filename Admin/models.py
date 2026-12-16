from django.db import models

#Create your models here.
class tbl_country(models.Model):
    country_name=models.CharField(max_length=30)    




class tbl_state(models.Model):
    state_name=models.CharField(max_length=30) 
    country=models.ForeignKey(tbl_country,on_delete=models.CASCADE) 


class tbl_district(models.Model):
    district_name= models.CharField(max_length=30)
    state=models.ForeignKey(tbl_state,on_delete=models.CASCADE) 
    


class tbl_place(models.Model):
    place_name=models.CharField(max_length=30)   
    district=models.ForeignKey(tbl_district,on_delete=models.CASCADE) 




class tbl_brand(models.Model):
    brand_name=models.CharField(max_length=30)    


# class tbl_category(models.Model):
#     category_name=models.CharField(max_length=30)

# class tbl_SubCategory(models.Model):
#     SubCategory_name=models.CharField(max_length=30)   
#     Category=models.ForeignKey(tbl_category,on_delete=models.CASCADE) 


class tbl_adminreg(models.Model):
    adminreg_name=models.CharField(max_length=30)    
    adminreg_email=models.CharField(max_length=30)
    adminreg_password=models.CharField(max_length=30)


class tbl_type(models.Model):
    type_name=models.CharField(max_length=30)    






class tbl_traveltype(models.Model):
    type_name=models.CharField(max_length=30)
    






