from django.contrib import admin
from .models import Customer, Account, Transaction, Product, AcquiredProduct

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('name', 'card_number', 'email')
    search_fields = ('name', 'card_number', 'email')


@admin.register(Account)
class AccountAdmin(admin.ModelAdmin):
    list_display = ('customer', 'account_type', 'balance')
    list_filter = ('account_type',)
    search_fields = ('customer__name', 'customer__card_number')


@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ('account', 'date', 'description', 'amount')
    list_filter = ('date',)
    search_fields = ('description',)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')


@admin.register(AcquiredProduct)
class AcquiredProductAdmin(admin.ModelAdmin):
    list_display = ('customer', 'product', 'purchase_date')
    list_filter = ('purchase_date',)
    search_fields = ('customer__name',)
