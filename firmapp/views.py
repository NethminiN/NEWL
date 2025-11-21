from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Sum
from .models import Member, Investment
from .forms import InvestmentForm

# Home page view
def home(request):
    form = InvestmentForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('home')  # refresh after saving

    # Get total investment per member
    member_totals = Member.objects.annotate(total=Sum('investment__amount')).order_by('name')
    grand_total = Investment.objects.aggregate(t=Sum('amount'))['t'] or 0

    context = {
        'form': form,
        'member_totals': member_totals,
        'grand_total': grand_total,
    }
    return render(request, 'firmapp/home.html', context)

# Funding page view
def funding(request):
    return render(request, 'firmapp/funding.html')

# Member investment history view
def member_history(request, member_id):
    member = get_object_or_404(Member, pk=member_id)
    investments = member.investment_set.order_by('created_at')
    total = investments.aggregate(t=Sum('amount'))['t'] or 0

    context = {
        'member': member,
        'investments': investments,
        'total': total,
    }
    return render(request, 'firmapp/member_history.html', context)

