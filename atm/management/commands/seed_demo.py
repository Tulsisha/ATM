from django.core.management.base import BaseCommand
from atm.models import ATMAccount, Transaction

class Command(BaseCommand):
    help = "Create or reset the local demo ATM account."

    def handle(self, *args, **options):
        account, created = ATMAccount.objects.get_or_create(
            account_number="1002003001",
            defaults={"customer_name": "Tulsi Demo", "balance": 25000},
        )
        account.customer_name = "Tulsi Demo"
        account.balance = 25000
        account.set_pin("1234")
        account.save()
        account.transactions.all().delete()
        self.stdout.write(self.style.SUCCESS(
            "Demo account ready: account 1002003001 | PIN 1234 | balance ₹25,000"
        ))
