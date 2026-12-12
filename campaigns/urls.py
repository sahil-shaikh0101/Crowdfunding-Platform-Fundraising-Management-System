from django.urls import path
from . import views
from django.contrib.auth.views import LogoutView
from .views import CustomLoginView

urlpatterns = [
    path('', views.campaign_list, name='campaign_list'),
    path('<int:pk>/', views.campaign_detail, name='campaign_detail'),
    path('create/', views.create_campaign, name='create_campaign'),
    path('category/<str:category>/', views.category_campaigns, name='category_campaigns'),
    path('campaigns/<int:campaign_id>/payment/', views.make_payment, name='make_payment'),
    path('payment/history/', views.payment_history, name='payment_history'),
    path('payment/details/', views.payment_details, name='payment_details'),
    path('search/', views.search_campaigns, name='search_campaigns'),
    path('logout/', LogoutView.as_view(next_page='campaign_list'), name='logout'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('delete-campaign/<int:pk>/', views.delete_campaign, name='delete_campaign'),

]
