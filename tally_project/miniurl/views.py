from django.contrib.auth.decorators import login_required
from django.contrib.auth import  authenticate,login as loginUser, logout
from hashlib import md5
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.shortcuts import render, redirect
from .forms import UrlForm
from .models import Url

@login_required(login_url='login')
def home(request):
    if request.user.is_authenticated:
        user = request.user
        form = UrlForm()
        schedules = Url.objects.filter(user = user )
        context = {
            'form' : form,
            'schedules' : schedules,
            'surl': request.get_host() + '/miniurl/'

        }
        return render(request, 'miniurl/home.html', context=context)
    return render(request, 'miniurl/register.html')

def routetoUrl(req, key):
    try:
        obj = Url.objects.get(short_url=key)
        obj.count = obj.count + 1
        obj.save()
       # print('HI ',obj)
        return redirect(obj.full_url)
    except:
        return redirect('home')




def login(request):
    if request.method == 'GET':
        form = AuthenticationForm()
        context = {
            'form': form
        }

        return render(request, 'miniurl/login.html', context=context)
    else:
        form = AuthenticationForm(data = request.POST)
        print(form.is_valid())
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username = username, password = password)
            print("Authenticated: ", user)

            if user is not None:
                loginUser(request, user)
                return redirect('home')
        else:
            context = {
                'form': form
            }
            return render(request, 'miniurl/login.html', context=context)

@login_required(login_url='login')
def signout(request):
    logout(request)
    return redirect('login')



def register(request):
    if request.method == 'GET':
        form = UserCreationForm()
        context = {
            "form": form
        }
        return render(request, 'miniurl/register.html', context=context)
    else:
        form = UserCreationForm(request.POST)
        context = {
            "form": form
        }
        if form.is_valid():
            user = form.save()
            print(user)
            if user is not None:
                return redirect('login')
        else:
            return render(request, 'miniurl/register.html', context=context)


@login_required(login_url='login')
def add_url(request):
    if request.user.is_authenticated:
        user = request.user
        print(user)
        form = UrlForm(request.POST)
        if form.is_valid():
            print(form.cleaned_data)
            full_url = request.POST.get('full_url')
            try:
                short_url = request.POST.get('short_url')
            except:
                return render(request, 'mini_url/index.html')
            if short_url:
                temp_url = short_url
            else:
                temp_url = md5(full_url.encode()).hexdigest()[:5]


            schedule = form.save(commit=False)

            schedule.user = user
            schedule.short_url = temp_url
            schedule.full_url = full_url
            schedule.count = 0
            schedule.save()

            return redirect('home')
        else:
            return render(request, 'miniurl/home.html', context={'form':form})

def delete_url(request, id):
    Url.objects.get(pk = id).delete()
    return redirect('home')