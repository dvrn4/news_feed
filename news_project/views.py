from django.shortcuts import render
from .models import News,Category




def news_list(request):
    news = News.objects.order_by('-created_at')
    categories = Category.objects.all
    context = {'news':news}
    return render(request, 'news/list.html', context=context)