from django.shortcuts import render,redirect,HttpResponse
from . models import Tweet
from .forms import CreateTweet
from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import login_required

# Create your views here.

def home(request):
    ttt=Tweet.objects.all()
    return render(request,'index.html',{'tvt':ttt,'CreateTweet':CreateTweet})

login_required
def dlt(request,id):
    d=Tweet.objects.get(id=id)
    d.delete()
    return redirect('home')

def createTweet(request):
    if request.method == 'POST':
        form = CreateTweet(request.POST,request.FILES)
        if form.is_valid():
            twet=form.save(commit=False)
            twet.user=request.user
            twet.save()
            return redirect('home')
    else:
        form = CreateTweet()
        return render(request,'createtweet.html',{'form':form})
    # return render(request,'createtweet.html',{"CreateTweet":CreateTweet})

def tweet_update(request,id):                    
    twet = get_object_or_404(Tweet,id=id)
    if request.method == 'POST':
        form = CreateTweet(request.POST, request.FILES, instance=twet)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = CreateTweet(instance=twet)
    return render(request, 'createtweet.html', {'form': form})

    
from django.db.models import Q

def search_results(request):
    query = request.GET.get('search')
    results = []
    if query:
        results = Tweet.objects.filter(
            Q(twt__icontains=query)
        )
    return render(request,'search_results.html',{'results': results, 'query':query})

