"""
URL configuration for advocate_now project.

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
from django.urls import path, include
from lawfirm.views import CustomPasswordResetView
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('lawfirm.urls')),

    # 1️⃣ Submit email page
    path('forgot-password/', CustomPasswordResetView.as_view(), name='password_reset'),

    # 2️⃣ After submitting email
    path('password_reset/done/',
         auth_views.PasswordResetDoneView.as_view(
             template_name='law/password_reset_done.html'
         ),
         name='password_reset_done'),

    # 3️⃣ Link from email → change password page
    path('reset/<uidb64>/<token>/',
         auth_views.PasswordResetConfirmView.as_view(
             template_name='law/password_reset_confirm.html'
         ),
         name='password_reset_confirm'),

    # 4️⃣ Password reset complete
    path('reset/done/',
         auth_views.PasswordResetCompleteView.as_view(
             template_name='law/password_reset_complete.html'
         ),
         name='password_reset_complete'),

         # ✅ THIS ONE IS THE IMPORTANT ONE (the link from your email)
    path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(
        template_name='law/password_reset_confirm.html'
    ), name='password_reset_confirm'),

]
