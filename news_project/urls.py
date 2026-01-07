from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

from news_project.views import news_list, news_detail, category_news

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', news_list, name='news_list'),
    path('news/<int:pk>/', news_detail, name='news_detail'),
    path('category/<int:pk>/', category_news, name='category_news'),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
