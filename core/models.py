from django.db import models

class Customer(models.Model):
    card_number = models.CharField(max_length=16, unique=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(blank=True, null=True)
    pin = models.CharField(max_length=10)

    def __str__(self):
        return f"{self.name} ({self.card_number})"


class Account(models.Model):
    ACCOUNT_TYPES = [
        ('current', 'Current Account'),
        ('savings', 'Savings Account'),
    ]

    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='accounts')
    account_type = models.CharField(max_length=10, choices=ACCOUNT_TYPES)
    balance = models.DecimalField(max_digits=12, decimal_places=2)
    account_number = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return f"{self.get_account_type_display()} - {self.customer.name}"


class Transaction(models.Model):
    account = models.ForeignKey(Account, on_delete=models.CASCADE, related_name='transactions')
    date = models.DateField()
    description = models.CharField(max_length=255)
    amount = models.DecimalField(max_digits=12, decimal_places=2)

    def __str__(self):
        return f"{self.date} - {self.description} - {self.amount}"


class Product(models.Model):
    PRODUCT_TYPES = [
        ('insurance', 'Insurance'),
        ('investment', 'Investment'),
        ('personal_loan', 'Personal Loan'),
        ('mortgage', 'Mortgage'),
    ]

    name = models.CharField(max_length=50, choices=PRODUCT_TYPES, unique=True)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)  # monthly payment or loan amount

    def save(self, *args, **kwargs):
        # Set default price for insurance if not already set
        if self.name == 'insurance' and (not self.price or self.price == 0):
            self.price = 100.00
        super().save(*args, **kwargs)

    @property
    def display_price(self):
        # Always show 100 for insurance if price is 0
        if self.name == 'insurance' and (not self.price or self.price == 0):
            return 100.00
        return self.price

    @property
    def display_name(self):
        # Change display for investment to Trading Account
        if self.name == 'investment':
            return "Trading Account"
        return self.get_name_display()

    def __str__(self):
        return self.display_name


class AcquiredProduct(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='products')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    purchase_date = models.DateField()
    amount = models.PositiveIntegerField(default=1)

    @property
    def total_value(self):
        return self.amount * self.product.price

    def __str__(self):
        return f"{self.customer.name} - {self.product.display_name} ({self.amount})"


class Notification(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    message = models.TextField()
    date_sent = models.DateTimeField(auto_now_add=True)
    read = models.BooleanField(default=False)

    def __str__(self):
        return f"Notification to {self.customer.name} on {self.date_sent}"


class CreditCard(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='credit_cards')
    card_number = models.CharField(max_length=16, unique=True)
    card_type = models.CharField(max_length=10, choices=[('debit', 'Debit'), ('credit', 'Credit')])
    expiry_date = models.DateField()
    cvv = models.CharField(max_length=4)

    def __str__(self):
        return f"{self.card_type.capitalize()} card ending in {self.card_number[-4:]}"


class DebitCard(models.Model):
    CARD_TYPE_CHOICES = [
        ('debit', 'Debit'),
        ('credit', 'Credit'),
    ]

    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='cards')
    card_number = models.CharField(max_length=16, unique=True)
    card_type = models.CharField(max_length=10, choices=CARD_TYPE_CHOICES)
    expiry_date = models.DateField()
    cvv = models.CharField(max_length=4)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.card_type.title()} Card ****{self.card_number[-4:]}"
