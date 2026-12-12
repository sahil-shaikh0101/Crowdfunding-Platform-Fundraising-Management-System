from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect
from campaigns.views import home_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('campaigns/', include('campaigns.urls')),  # this handles all campaign routes
    path('accounts/', include('django.contrib.auth.urls')),
    path('', lambda request: redirect('campaign_list')),  
    path('', home_view, name='home'),

]

