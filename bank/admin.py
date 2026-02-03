from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, WithdrawLog, RechargeLog

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (("Balance", {"fields": ("money",)}),)
    list_display = ("email", "username", "money", "is_staff", "is_active")

@admin.register(WithdrawLog)
class WithdrawLogAdmin(admin.ModelAdmin):
    list_display = ("user", "amount", "created_time")
    search_fields = ("user__email",)

@admin.register(RechargeLog)
class RechargeLogAdmin(admin.ModelAdmin):
    list_display = ("user", "amount", "created_time")
    search_fields = ("user__email",)
