from django.contrib import admin
from django.urls import path, include
from app import views

urlpatterns = [
    path('', views.IndexView.as_view(), name='portfolio'),
    path('fitnessproject/', include('app.urls')),
    path('admin/', admin.site.urls),
]