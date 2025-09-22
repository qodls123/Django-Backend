from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import DietLog, Item, AuthUser
# Register your models here.

admin.site.register(DietLog)
admin.site.register(Item)

class AuthUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        (None, {'fields': ('picture',)}),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {'fields': ('picture',)}),
    )

admin.site.register(AuthUser, AuthUserAdmin)