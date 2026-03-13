
from django.shortcuts import render,redirect
from django.http import JsonResponse
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt
from .models import Task

def home(request):
    return render(request,'index.html')

@csrf_exempt
def signup(request):
    if request.method=='POST':
        User.objects.create_user(
        username=request.POST.get('username'),
        email=request.POST.get('email'),
        password=request.POST.get('password'))
        return JsonResponse({'message':'User created'})

@csrf_exempt
def login_user(request):
    if request.method=='POST':
        user=authenticate(
        username=request.POST.get('username'),
        password=request.POST.get('password'))
        if user:
            login(request,user)
            return JsonResponse({'message':'Login success'})
        return JsonResponse({'error':'Invalid login'})

@login_required
def dashboard(request):
    return render(request,'dashboard.html')

@csrf_exempt
@login_required
def create_task(request):
    if request.method=='POST':
        Task.objects.create(
        title=request.POST.get('title'),
        description=request.POST.get('description'),
        user=request.user)
        return JsonResponse({'message':'Task added'})

@login_required
def get_tasks(request):
    tasks=Task.objects.filter(user=request.user)
    data=[{
    'id':t.id,
    'title':t.title,
    'description':t.description,
    'completed':t.completed
    } for t in tasks]
    return JsonResponse(data,safe=False)

@csrf_exempt
@login_required
def complete_task(request,id):
    task=Task.objects.get(id=id,user=request.user)
    task.completed=True
    task.save()
    return JsonResponse({'message':'completed'})

@csrf_exempt
@login_required
def delete_task(request,id):
    Task.objects.get(id=id,user=request.user).delete()
    return JsonResponse({'message':'deleted'})

def logout_user(request):
    logout(request)
    return redirect('/')
