from django.urls import path
from django.views.generic import TemplateView
from .views import WithdrawView, RechargeView, flag_view, reset_view, status_view, buy_flag, buy_love

urlpatterns = [
    path("withdraw", WithdrawView.as_view(), name="withdraw"),
    path("recharge", RechargeView.as_view(), name="recharge"),
    path("flag", flag_view, name="flag"),
    path("reset", reset_view, name="reset"),
    path("status", status_view, name="status"),
    path("buy/flag", buy_flag, name="buy_flag"),
    path("buy/love", buy_love, name="buy_love"),
    path("purchase_flag", TemplateView.as_view(template_name="purchase_flag.html"), name="purchase_flag"),
]
