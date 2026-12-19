from decimal import Decimal, InvalidOperation
from functools import wraps
from django.contrib import messages
from django.db import transaction
from django.shortcuts import render, redirect
from django.views.decorators.http import require_POST
from .models import ATMAccount, Transaction

SESSION_KEY = "atm_account_id"

def current_account(request):
    account_id = request.session.get(SESSION_KEY)
    if not account_id:
        return None
    return ATMAccount.objects.filter(pk=account_id).first()

def atm_required(view):
    @wraps(view)
    def wrapped(request, *args, **kwargs):
        if current_account(request) is None:
            messages.error(request, "Please enter your account number and PIN first.")
            return redirect("login")
        return view(request, *args, **kwargs)
    return wrapped

def login_view(request):
    if current_account(request):
        return redirect("dashboard")
    if request.method == "POST":
        account_number = request.POST.get("account_number", "").strip()
        pin = request.POST.get("pin", "").strip()
        account = ATMAccount.objects.filter(account_number=account_number).first()
        if account and len(pin) == 4 and pin.isdigit() and account.check_pin(pin):
            request.session.cycle_key()
            request.session[SESSION_KEY] = account.pk
            messages.success(request, f"Welcome, {account.customer_name}!")
            return redirect("dashboard")
        messages.error(request, "Invalid account number or PIN. Please try again.")
    return render(request, "atm/login.html")

@atm_required
def dashboard(request):
    account = current_account(request)
    recent = account.transactions.all()[:5]
    return render(request, "atm/dashboard.html", {"account": account, "recent": recent})

def parse_amount(raw):
    try:
        amount = Decimal(raw).quantize(Decimal("0.01"))
        if amount <= 0 or amount > Decimal("1000000"):
            return None
        return amount
    except (InvalidOperation, TypeError):
        return None

@atm_required
@require_POST
def deposit(request):
    account = current_account(request)
    amount = parse_amount(request.POST.get("amount"))
    if amount is None:
        messages.error(request, "Enter a valid amount greater than ₹0.")
        return redirect("dashboard")
    with transaction.atomic():
        account = ATMAccount.objects.select_for_update().get(pk=account.pk)
        account.balance += amount
        account.save(update_fields=["balance"])
        Transaction.objects.create(account=account, transaction_type=Transaction.DEPOSIT,
                                   amount=amount, balance_after=account.balance,
                                   note="Cash deposit")
    messages.success(request, f"₹{amount:,.2f} deposited successfully.")
    return redirect("dashboard")

@atm_required
@require_POST
def withdraw(request):
    account = current_account(request)
    amount = parse_amount(request.POST.get("amount"))
    if amount is None:
        messages.error(request, "Enter a valid amount greater than ₹0.")
        return redirect("dashboard")
    if amount != amount.to_integral_value() or int(amount) % 500 != 0:
        messages.error(request, "For this demo, withdrawal must be in multiples of ₹500.")
        return redirect("dashboard")
    with transaction.atomic():
        account = ATMAccount.objects.select_for_update().get(pk=account.pk)
        if amount > account.balance:
            messages.error(request, "Insufficient balance.")
            return redirect("dashboard")
        account.balance -= amount
        account.save(update_fields=["balance"])
        Transaction.objects.create(account=account, transaction_type=Transaction.WITHDRAWAL,
                                   amount=amount, balance_after=account.balance,
                                   note="Cash withdrawal")
    messages.success(request, f"₹{amount:,.2f} withdrawn successfully.")
    return redirect("dashboard")

@atm_required
@require_POST
def change_pin(request):
    account = current_account(request)
    old_pin = request.POST.get("old_pin", "").strip()
    new_pin = request.POST.get("new_pin", "").strip()
    confirm_pin = request.POST.get("confirm_pin", "").strip()
    if not account.check_pin(old_pin):
        messages.error(request, "Current PIN is incorrect.")
    elif len(new_pin) != 4 or not new_pin.isdigit():
        messages.error(request, "New PIN must contain exactly 4 digits.")
    elif new_pin != confirm_pin:
        messages.error(request, "New PIN and confirmation do not match.")
    elif new_pin == old_pin:
        messages.error(request, "Choose a PIN different from your current PIN.")
    else:
        account.set_pin(new_pin)
        account.save(update_fields=["pin_hash"])
        messages.success(request, "Your PIN has been changed.")
    return redirect("dashboard")

@atm_required
def transactions(request):
    account = current_account(request)
    return render(request, "atm/transactions.html",
                  {"account": account, "transactions": account.transactions.all()[:50]})

def logout_view(request):
    request.session.flush()
    messages.success(request, "You have been logged out safely.")
    return redirect("login")
