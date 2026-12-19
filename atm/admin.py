from django.contrib import admin
from .models import ATMAccount, Transaction

@admin.register(ATMAccount)
class ATMAccountAdmin(admin.ModelAdmin):
    list_display = ("account_number", "customer_name", "balance")
    search_fields = ("account_number", "customer_name")

@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ("account", "transaction_type", "amount", "balance_after", "created_at")
    list_filter = ("transaction_type", "created_at")
