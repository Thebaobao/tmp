import os
import time
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import HttpResponse
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views import generic
from . import forms, models
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.db.utils import OperationalError
from django.views.decorators.http import require_POST
from django.db.models import F

class WithdrawView(LoginRequiredMixin, generic.FormView):
    template_name = "withdraw.html"
    form_class = forms.WithdrawForm
    success_url = reverse_lazy("withdraw")

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["user"] = self.request.user
        return kwargs

    def form_valid(self, form):
        amount = form.cleaned_data["amount"]
        with transaction.atomic():
            time.sleep(1.0)
            user = models.User.objects.get(pk=self.request.user.pk)
            if user.money >= amount:
                user.money = F('money') - amount
                user.save()
                models.WithdrawLog.objects.create(user=user, amount=amount)
        
        user.refresh_from_db()
        if user.money < 0:
            return HttpResponse(os.environ.get("FLAG", "flag{flag_test}"))
            
        return redirect(self.get_success_url())

class RechargeView(LoginRequiredMixin, generic.FormView):
    template_name = "recharge.html"
    form_class = forms.RechargeForm
    success_url = reverse_lazy("recharge")

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["user"] = self.request.user
        return kwargs

    def form_valid(self, form):
        amount = form.cleaned_data["amount"]
        with transaction.atomic():
            user = models.User.objects.get(pk=self.request.user.pk)
            user.money = F('money') + amount
            user.save()
            models.RechargeLog.objects.create(user=user, amount=amount)
        return redirect(self.get_success_url())

@login_required
def buy_flag(request):
    price = 50
    with transaction.atomic():
        u = models.User.objects.get(pk=request.user.pk)
        if u.money >= price:
            u.money = F('money') - price
            u.save()
            return HttpResponse(os.environ.get("FLAG", "flag{flag_test}"))
    return HttpResponse("余额不足")

@login_required
def buy_love(request):
    price = 5
    with transaction.atomic():
        u = models.User.objects.get(pk=request.user.pk)
        if u.money >= price:
            u.money = F('money') - price
            u.save()
            return HttpResponse("love❤")
    return HttpResponse("余额不足")

def flag_view(request):
    if not request.user.is_authenticated:
        return redirect("login")
    if request.user.money < 0:
        return HttpResponse(os.environ.get("FLAG", "flag{flag_test}"))
    return HttpResponse("条件未满足")

@login_required
def reset_view(request):
    request.user.money = 0
    request.user.save()
    models.RechargeLog.objects.filter(user=request.user).delete()
    models.WithdrawLog.objects.filter(user=request.user).delete()
    return HttpResponse("OK")

@login_required
def status_view(request):
    return HttpResponse(str(request.user.money))
