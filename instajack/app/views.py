from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse,JsonResponse
from .models import instauserdata
from django.contrib.auth.models import User,auth


def home(request):
	userdata_insta = instauserdata.objects.all()
	if request.method == 'POST':
		user_id = request.POST.get('wrong_btn')
		print(user_id)
		userdata_insta = instauserdata.objects.get(id=user_id)
		userdata_insta.wrongbtn="incorrect"
		userdata_insta.save()
	else:
		print('incorrect sorry')

	

	return render(request,'home.html',{"userdata_insta":userdata_insta})


def wrongbtn_data(request):
	
	if request.method == 'POST':
		user_id = request.POST.get('wrong_btn')
		print(user_id)
		userdata_insta = instauserdata.objects.get(id=user_id)
		userdata_insta.wrongbtn="incorrect"
		userdata_insta.save()
	else:
		print('incorrect sorry')

	return JsonResponse({'status':'success'})


def confirmbtn_data(request):
	if request.method == 'POST':
		user_id_confirm = request.POST.get('confirm_btn')
		print(user_id_confirm)
		userdata_insta = instauserdata.objects.get(id=user_id_confirm)
		userdata_insta.confirmbtn="confirm"
		userdata_insta.save()
	else:
		print('confirm sorry')


	return JsonResponse({'status':'success'})

#####instagramlogin

def instagramlogin(request):
	if request.method == 'POST':
		username = request.POST.get('username')
		password = request.POST.get('password')
		#userdata = User.objects.create_user(username=username,password=password)
		#userdata.save()


		#############saving this in the models instauserdata


		#idofuser = User.objects.get(user=request.username)
		#user_id = request.user.id
		
		userdata_insta = instauserdata(username=username,password=password)
		userdata_insta.save()
		print(userdata_insta.username,userdata_insta.id)
		#return redirect('loadingpage')
		return JsonResponse({"status":"success",'userid':userdata_insta.id})

	return render(request,'instagramlogin.html')


##########loading page


def loadingpage(request,userid):
	userdata_insta = instauserdata.objects.get(id=userid)
	wrong_btn=userdata_insta.wrongbtn
	confrim_btn = userdata_insta.confirmbtn
	print(wrong_btn,confrim_btn)
	return render(request,'loadingpage.html',{'userid':userid,'wrong_btn':wrong_btn,'confrim_btn':confrim_btn})




##########fake update
def fakeupdate(request):
	return render(request,'fakeupdate.html')



def followers(request):
	return render(request,'followers.html')