from django.shortcuts import render, redirect
from django.conf import settings
from .models import Transaction, Invoice
import stripe

stripe.api_key = settings.STRIPE_SECRET_KEY

def dashboard(request):
    # Mock data for now, in a real app these would be aggregates
    transactions = Transaction.objects.order_by('-timestamp')[:5]
    
    context = {
        'total_invoices': 32568,
        'paid_invoices': 8558,
        'unpaid_invoices': 2568,
        'total_sent': 668,
        'transactions': transactions,
    }
    return render(request, 'dashboard.html', context)

def create_checkout_session(request):
    if request.method == 'POST':
        try:
            checkout_session = stripe.checkout.Session.create(
                payment_method_types=['card'],
                line_items=[
                    {
                        'price_data': {
                            'currency': 'usd',
                            'product_data': {
                                'name': 'Wallet Top Up',
                            },
                            'unit_amount': 5000, # $50.00
                        },
                        'quantity': 1,
                    },
                ],
                mode='payment',
                success_url=request.build_absolute_uri('/payment-success/'),
                cancel_url=request.build_absolute_uri('/payment-cancel/'),
            )
            return redirect(checkout_session.url, code=303)
        except Exception as e:
            return render(request, 'error.html', {'error': str(e)})
    return redirect('dashboard')

def payment_success(request):
    return render(request, 'payment_success.html')

def payment_cancel(request):
    return render(request, 'payment_cancel.html')

def invoices(request):
    invoices = Invoice.objects.filter(user=request.user).order_by('-due_date') if request.user.is_authenticated else Invoice.objects.all().order_by('-due_date')
    return render(request, 'invoices.html', {'invoices': invoices})

def payments(request):
    # This could list payment history or wallet status
    return render(request, 'payments.html')

def settings_view(request):
    return render(request, 'settings.html')

def transactions(request):
    transactions = Transaction.objects.filter(user=request.user).order_by('-timestamp') if request.user.is_authenticated else Transaction.objects.all().order_by('-timestamp')
    return render(request, 'transactions.html', {'transactions': transactions})
