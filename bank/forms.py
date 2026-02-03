from django import forms
from . import models

class WithdrawForm(forms.Form):
    amount = forms.IntegerField(
        min_value=1,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '请输入提现金额'})
    )

    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop("user", None)
        super().__init__(*args, **kwargs)

    def clean_amount(self):
        amount = self.cleaned_data["amount"]
        if amount > self.user.money:
            raise forms.ValidationError("余额不足")
        return amount

class RechargeForm(forms.Form):
    amount = forms.IntegerField(
        min_value=1, 
        initial=10,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'readonly': 'readonly'})
    )

    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop("user", None)
        super().__init__(*args, **kwargs)

    def clean_amount(self):
        amount = self.cleaned_data["amount"]
        if models.RechargeLog.objects.filter(user=self.user).exists():
            raise forms.ValidationError("已领取过新人红包")
        if amount > 10:
            raise forms.ValidationError("超出红包金额上限")
        return amount
