from django import forms


class BookSearchForm(forms.Form):
    q = forms.CharField(required=False, label='', widget=forms.TextInput(
        attrs={'placeholder': 'Search title, author...', 'class': 'form-control'}))
    category = forms.CharField(required=False)
    min_price = forms.DecimalField(required=False, min_value=0, widget=forms.NumberInput(
        attrs={'class': 'form-control', 'step': '0.01', 'placeholder': 'Min price'}))
    max_price = forms.DecimalField(required=False, min_value=0, widget=forms.NumberInput(
        attrs={'class': 'form-control', 'step': '0.01', 'placeholder': 'Max price'}))