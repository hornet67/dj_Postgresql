from django.db import models

# Create your models here.

class Auther(models.Model):
    name = models.CharField(max_length=25)
    title  = models.CharField(max_length=30)



class UserProfile(models.Model):
    sl = models.IntegerField(unique=True)
    qr_url = models.TextField(unique=True, null=True, blank=True)
    u_id = models.IntegerField(unique=True, null=True, blank=True)
    reg_no = models.CharField(max_length=255, unique=True)
    name = models.CharField(max_length=255)
    phone = models.CharField(max_length=50, null=True, blank=True)
    duplicate = models.BooleanField(default=False)
    gender = models.CharField(max_length=50)
    age = models.IntegerField(null=True, blank=True)
    dob = models.DateField(null=True, blank=True)
    occupation = models.CharField(max_length=255, null=True, blank=True)
    qt_status = models.CharField(max_length=15, help_text='graduate/pro-master')
    quantum = models.BooleanField(default=False)
    quantier = models.BooleanField(default=False)
    ardentier = models.BooleanField(default=False)
    branch =branch = models.CharField(max_length=255, null=True, blank=True)#its a forigenkey
    job_status = models.BooleanField(default=False)
    psyche_certificate = models.BooleanField(default=False)
    sp = models.BooleanField(default='0', help_text='Special Program')
    group = models.CharField(max_length=255, null=True, blank=True)
    call = models.CharField(max_length=20, null=True, blank=True)
    sms = models.BooleanField(default=False)
    color = models.CharField(max_length=50, null=True, blank=True, help_text='red/green')
    barcode = models.BooleanField(default=False)
    new_barcode = models.CharField(max_length=255, null=True, blank=True)
    new_barcode_sl = models.CharField(max_length=255, null=True, blank=True)
    barcode_delivery = models.BooleanField(default=False)
    first_attend = models.DateField(null=True, blank=True)
    last_attend = models.DateField(null=True, blank=True)
    image = models.BinaryField(null=True, blank=True)
    status = models.SmallIntegerField(default=1)
    added_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.name