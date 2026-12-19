from django.db import models
from django.contrib.auth.hashers import make_password, check_password

class ATMAccount(models.Model):
    account_number = models.CharField(max_length=20, unique=True)
    customer_name = models.CharField(max_length=100)
    pin_hash = models.CharField(max_length=128)
    balance = models.DecimalField(max_digits=12, decimal_places=2, default=25000)

    def set_pin(self, raw_pin):
        self.pin_hash = make_password(raw_pin)

    def check_pin(self, raw_pin):
        return check_password(raw_pin, self.pin_hash)

    def __str__(self):
        return f"{self.customer_name} ({self.account_number})"


class Transaction(models.Model):
    DEPOSIT = "DEPOSIT"
    WITHDRAWAL = "WITHDRAWAL"
    TYPES = [(DEPOSIT, "Deposit"), (WITHDRAWAL, "Withdrawal")]

    account = models.ForeignKey(ATMAccount, on_delete=models.CASCADE, related_name="transactions")
    transaction_type = models.CharField(max_length=10, choices=TYPES)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    balance_after = models.DecimalField(max_digits=12, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    note = models.CharField(max_length=120, blank=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.transaction_type} ₹{self.amount} - {self.account.account_number}"
