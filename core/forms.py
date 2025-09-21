from django import forms

class LoginForm(forms.Form):
    card_number = forms.CharField(label='Debit card number', max_length=16)
    pin = forms.CharField(label='PIN', widget=forms.PasswordInput)

class AddCardForm(forms.Form):
    card_number = forms.CharField(label='Card Number', max_length=16)
    card_type = forms.ChoiceField(label='Card Type', choices=[('debit', 'Debit'), ('credit', 'Credit')])
    expiry_date = forms.DateField(label='Expiry Date', widget=forms.DateInput(attrs={'type': 'date'}))
    cvv = forms.CharField(label='CVV', max_length=4, widget=forms.PasswordInput)