from django.core.management.base import BaseCommand
from core.models import Customer, Account, Transaction, Product, AcquiredProduct, CreditCard, DebitCard
from django.utils import timezone
import random
from datetime import timedelta

class Command(BaseCommand):
    help = 'Load fake data for customers, accounts, transactions, products, and cards.'

    def handle(self, *args, **kwargs):
        self.stdout.write('Loading fake data...')

        # Clear existing data
        Transaction.objects.all().delete()
        Account.objects.all().delete()
        AcquiredProduct.objects.all().delete()
        Customer.objects.all().delete()
        Product.objects.all().delete()
        CreditCard.objects.all().delete()
        DebitCard.objects.all().delete()

        # Create Products (use choice keys for 'name')
        products = [
            {'name': 'insurance', 'description': 'Protect your assets'},
            {'name': 'investment', 'description': 'Grow your wealth'},
            {'name': 'personal_loan', 'description': 'Loan with low interest'},
            {'name': 'mortgage', 'description': 'Home loan options'},
        ]

        product_objs = []
        for p in products:
            prod = Product.objects.create(name=p['name'], description=p['description'])
            product_objs.append(prod)

        # Create Customers and related data
        for i in range(10):
            customer = Customer.objects.create(
                card_number=f'40000000000000{i:02d}',
                name=f'Customer {i+1}',
                email=f'customer{i+1}@example.com'
            )

            # Create Accounts for each customer
            current = Account.objects.create(
                customer=customer,
                account_type='current',
                balance=random.uniform(1000, 5000)
            )
            savings = Account.objects.create(
                customer=customer,
                account_type='savings',
                balance=random.uniform(5000, 20000)
            )

            # Create a debit card
            DebitCard.objects.create(
                customer=customer,
                card_number=f'50000000000000{i:02d}',
                expiration_date=timezone.now().date() + timedelta(days=365*3),
                cvv=str(random.randint(100, 999))
            )

            # Create a credit card
            CreditCard.objects.create(
                customer=customer,
                card_number=f'60000000000000{i:02d}',
                expiration_date=timezone.now().date() + timedelta(days=365*3),
                cvv=str(random.randint(100, 999)),
                credit_limit=random.randint(1000, 5000)
            )

            # Create Transactions (last 3 months) for each account
            for account in [current, savings]:
                for _ in range(20):  # 20 transactions per account
                    date = timezone.now().date() - timedelta(days=random.randint(0, 90))
                    amount = random.uniform(-500, 500)
                    description = f'Transaction {_} for {account.account_type}'
                    Transaction.objects.create(
                        account=account,
                        date=date,
                        amount=amount,
                        description=description
                    )

            # Assign some products randomly
            acquired = random.sample(product_objs, random.randint(0, len(product_objs)))
            for prod in acquired:
                AcquiredProduct.objects.create(
                    customer=customer,
                    product=prod,
                    purchase_date=timezone.now().date() - timedelta(days=random.randint(0, 365))
                )

        self.stdout.write(self.style.SUCCESS('Fake data loaded successfully!'))
