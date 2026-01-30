from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('create-checkout-session/', views.create_checkout_session, name='create-checkout-session'),
    path('payment-success/', views.payment_success, name='payment-success'),
    path('payment-cancel/', views.payment_cancel, name='payment-cancel'),
    path('invoices/', views.invoices, name='invoices'),
    path('payments/', views.payments, name='payments'),
    path('settings/', views.settings_view, name='settings'),
    path('transactions/', views.transactions, name='transactions'),
]
