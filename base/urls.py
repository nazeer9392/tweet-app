
from django.urls import path
from.import views

urlpatterns = [
  
    path('',views.home,name="home"),
    path('dlt/<int:id>',views.dlt,name='dlt'),
    path('tweet/create/',views.createTweet,name='create'),
    path('tweet/<int:id>/update/',views.tweet_update,name='twt_update'),
    path('search/', views.search_results, name='search_results'),

]