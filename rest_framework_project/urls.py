"""
URL configuration for rest_framework_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from django.urls import path,include
from generics_crud.views import MucianCreateView,health_check,MucianDetailView,StudentApi,fetch_all_students
from jwt_auth.views import RegisterView,LoginView
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', health_check),
    path('api-auth/', include('rest_framework.urls')),
    path('api/mucian/',  MucianCreateView.as_view()),
    path('api/mucian/<int:pk>/',  MucianDetailView.as_view()),
    path('api/create-student/',  StudentApi.as_view()),
    path('api/get-student/<int:student_id>',  StudentApi.as_view()),
    path('students/',  fetch_all_students),
    path('api/login/', LoginView.as_view(), name='token_obtain_pair'),
     path('api/register/', RegisterView.as_view(), name="sign_up"),
    
]
