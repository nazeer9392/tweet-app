from django.contrib import admin
from .models import Tweet
# Register your models here.
class Tweetadmin(admin.ModelAdmin):
    model=Tweet
    list_display=['id','image','twt','posted_at']
admin.site.register(Tweet,Tweetadmin)

