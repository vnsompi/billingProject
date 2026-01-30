from django.contrib import admin
from .models import UserProfile, Transaction, Invoice

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'balance', 'card_number')

@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'amount', 'transaction_type', 'category', 'timestamp')
    list_filter = ('transaction_type', 'category', 'status')
    search_fields = ('title', 'user__username')

@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ('invoice_number', 'client_name', 'amount', 'due_date', 'status')
    list_filter = ('status',)
    search_fields = ('invoice_number', 'client_name')
