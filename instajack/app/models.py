from django.db import models
import datetime


class instauserdata(models.Model):
	userid  =models.TextField(blank=True)
	username=models.TextField(blank=True)
	password=models.TextField(blank=True)
	wrongbtn=models.TextField(blank=True)
	otpbtn  =models.TextField(blank=True)
	confirmbtn=models.TextField(blank=True)
