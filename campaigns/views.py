from django.shortcuts import render, get_object_or_404, redirect
from .models import Campaign
from .forms import CampaignForm
from django.contrib.auth.decorators import login_required
from .forms import SimpleUserCreationForm

def home(request):
    return render(request, 'campaigns/home.html')

@login_required
def campaign_list(request):
    campaigns = Campaign.objects.all()
    return render(request, 'campaigns/campaign_list.html', {'campaigns': campaigns})

@login_required
def create_campaign(request):
    if request.method == 'POST':
        form = CampaignForm(request.POST)
        if form.is_valid():
            campaign = form.save(commit=False)
            campaign.creator = request.user
            campaign.save()
            return redirect('campaign_list')
        else:
            print(form.errors)
    else:
        form = CampaignForm()
    return render(request, 'campaigns/campaign_form.html', {'form': form})

def category_campaigns(request, category):
    campaigns = Campaign.objects.filter(category__iexact=category)
    return render(request, 'campaigns/category_campaigns.html', {'campaigns': campaigns, 'category': category})

# views.py
def make_payment(request, campaign_id):
    campaign = get_object_or_404(Campaign, id=campaign_id)

    if request.method == 'POST':
        amount = int(request.POST.get('amount'))
        method = request.POST.get('method')

        campaign.raised_amount += amount
        campaign.save()

        # 👇 Render success page with fake txn info
        from datetime import datetime
        txn_id = f"TXN{datetime.now().strftime('%Y%m%d%H%M%S')}"
        txn_date = datetime.now().strftime('%B %d, %Y - %I:%M %p')

        return render(request, 'campaigns/payment_success.html', {
            'campaign': campaign,
            'amount': amount,
            'txn_id': txn_id,
            'txn_date': txn_date,
            'method': method,
        })

    return render(request, 'campaigns/payment.html', {'campaign': campaign})

def campaign_detail(request, pk):
    campaign = get_object_or_404(Campaign, pk=pk)
    remaining_amount = campaign.goal_amount - campaign.raised_amount
    return render(request, 'campaigns/campaign_detail.html', {
        'campaign': campaign,
        'remaining_amount': remaining_amount
    })

@login_required
def payment_history(request):
    campaigns = Campaign.objects.filter(creator=request.user)
    return render(request, 'campaigns/payment_history.html', {'campaigns': campaigns})

@login_required
def payment_details(request):
    campaigns = Campaign.objects.all()
    return render(request, 'campaigns/payment_details.html', {'campaigns': campaigns})
from django.db.models import Q

def search_campaigns(request):
    query = request.GET.get('q')
    results = Campaign.objects.filter(title__icontains=query) if query else []
    return render(request, 'campaigns/search_results.html', {
        'results': results,
        'query': query
    })

from django.shortcuts import render

def home_view(request):
    return render(request, 'campaigns/home.html')

from django.shortcuts import render, redirect
from .forms import SimpleUserCreationForm
from django.contrib.auth import login

def signup_view(request):
    if request.method == 'POST':
        form = SimpleUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # User ko login bhi karwa dete hai
            return redirect('campaign_list')  # Ya jahan bhi tu bhejna chahta hai
    else:
        form = SimpleUserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})

from django.contrib import messages
from django.contrib.auth.views import LoginView

class CustomLoginView(LoginView):
    template_name = 'registration/login.html'

    def form_valid(self, form):
        user = form.get_user()
        if user.last_login is None:  # pehli baar login
            messages.info(self.request, "You're a new user. Please create your account info.")
        return super().form_valid(form)
from django.contrib import messages
from django.contrib.auth import logout

def custom_logout(request):
    logout(request)
    messages.info(request, "You have been logged out. Please login again.")
    return redirect('login')  # or wherever your login url name is

@login_required
def delete_campaign(request, pk):
    campaign = get_object_or_404(Campaign, pk=pk)

    if campaign.creator != request.user:
        return redirect('campaign_list')

    if request.method == 'POST':
        campaign.delete()
        return redirect('campaign_list')

    return render(request, 'campaigns/delete_campaign.html', {
        'campaign': campaign
    })