from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .forms import LoginForm, AddCardForm
from .models import (
    Customer, Account, AcquiredProduct, Product,
    CreditCard, DebitCard
)
from django.http import HttpResponse
from django.utils import timezone


def login_view(request):
    error = None

    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            card_number = form.cleaned_data['card_number']
            pin = form.cleaned_data['pin']
            try:
                customer = Customer.objects.get(card_number=card_number, pin=pin)
                request.session['customer_id'] = customer.id
                return redirect('dashboard')
            except Customer.DoesNotExist:
                error = 'Invalid card number or PIN'
    else:
        form = LoginForm()

    return render(request, 'core/login.html', {'form': form, 'error': error})


def logout_view(request):
    """Logs out the customer by clearing the session."""
    request.session.flush()
    return redirect('login')


def dashboard_view(request):
    customer_id = request.session.get('customer_id')
    if not customer_id:
        return redirect('login')

    customer = get_object_or_404(Customer, id=customer_id)
    accounts = customer.accounts.all()
    acquired_products = customer.products.all()
    debit_cards = customer.cards.filter(card_type='debit')
    credit_cards = customer.credit_cards.all()  # ✅ Correct related_name

    return render(request, 'core/dashboard.html', {
        'customer': customer,
        'accounts': accounts,
        'acquired_products': acquired_products,
        'debit_cards': debit_cards,
        'credit_cards': credit_cards,
    })


def account_detail_view(request, account_id):
    customer_id = request.session.get('customer_id')
    if not customer_id:
        return redirect('login')

    account = get_object_or_404(Account, id=account_id, customer_id=customer_id)
    transactions = account.transactions.order_by('-date')

    return render(request, 'core/account_detail.html', {
        'account': account,
        'transactions': transactions,
    })


def product_detail_view(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    if request.method == 'POST':
        customer_id = request.session.get('customer_id')
        if not customer_id:
            return redirect('login')
        customer = get_object_or_404(Customer, id=customer_id)

        amount = int(request.POST.get('amount', 1))
        AcquiredProduct.objects.create(
            customer=customer,
            product=product,
            purchase_date=timezone.now(),
            amount=amount
        )

        messages.success(request, f'You have successfully purchased {amount} of {product.get_name_display()}')
        return redirect('dashboard')

    return render(request, 'core/product_detail.html', {'product': product})


def product_list_view(request):
    products = Product.objects.all()
    return render(request, 'core/product_list.html', {'products': products})


def add_card_view(request):
    customer_id = request.session.get('customer_id')
    if not customer_id:
        return redirect('login')
    customer = get_object_or_404(Customer, id=customer_id)

    if request.method == 'POST':
        form = AddCardForm(request.POST)
        if form.is_valid():
            card_number = form.cleaned_data['card_number']
            card_type = form.cleaned_data['card_type']
            expiry_date = form.cleaned_data['expiry_date']
            cvv = form.cleaned_data['cvv']

            if card_type == 'debit':
                DebitCard.objects.create(
                    customer=customer,
                    card_number=card_number,
                    card_type=card_type,
                    expiry_date=expiry_date,
                    cvv=cvv
                )
            else:  # credit
                CreditCard.objects.create(
                    customer=customer,  # ✅ Use Customer instance
                    card_number=card_number,
                    card_type=card_type,
                    expiry_date=expiry_date,
                    cvv=cvv
                )

            messages.success(request, 'Card added successfully.')
            return redirect('dashboard')
    else:
        form = AddCardForm()

    return render(request, 'core/add_card.html', {'form': form})


def test_view(request):
    return HttpResponse("Hello from core app!")
