"""
URL configuration for myproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
# yahn views ko import karna hoga jisse ki hum aboutUs function ko url se connect kar sake
from myproject import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.homePage),
    # ya jo empty ' ' hy uska matlab hy k jab hum apni website ko open karenge tou homePage function call hoga aur index.html file render hogi.
    # aur empty ' ' ka mtlb hy k ya loacal host 8000/ ko hit krti hy
    path('about/', views.aboutUs, name='aboutUs'),
    path('course/', views.course),
    path('course/<int:course_id>/', views.courseDetails), 
    # DYNAMIC URL bnany ka trika yay h k url may <> ya sign lgao aur us may parameter aur parameter ki type define krdo bs.
    # Aur agr ap k url may kisi bhi type ka data a skta hy tou parameter ki type define na karo
    path('userform/', views.userForm),
    path('thankyou/', views.thankyou, name='thankyou'),
    path('calculator/', views.calculator, name='calculator'),
    path('saveevenodd/', views.saveevenodd, name='saveevenodd'),
    path('modelsData/', views.modelsData, name='modelsData'),
]

