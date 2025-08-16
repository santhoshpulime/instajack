from django.urls import path
from . import views
urlpatterns = [
	path('home',views.home,name="home"),
	path('instagramlogin',views.instagramlogin,name="instagramlogin"),
	path('loadingpage/<int:userid>/',views.loadingpage,name="loadingpage"),
	path('',views.fakeupdate,name="fakeupdate"),
	path('confirmbtn_data',views.confirmbtn_data,name="confirmbtn_data"),
	path('wrongbtn_data',views.wrongbtn_data,name="wrongbtn_data"),
	path('followers',views.followers,name="followers"),

]