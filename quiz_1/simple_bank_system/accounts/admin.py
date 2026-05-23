# =============================================================================
# accounts/admin.py
# =============================================================================
# Registers our Account model with Django's admin panel.
# Visit http://127.0.0.1:8000/admin/ to manage accounts visually.
# =============================================================================

from django.contrib import admin
from .models import Account


@admin.register(Account)
class AccountAdmin(admin.ModelAdmin):
    """
    Customizes how Account objects appear in the Django Admin interface.
    """

    # Columns to show in the list view
    list_display = ("id", "name", "_balance")

    # Enable search by account holder name
    search_fields = ("name",)

    # Sort by name by default
    ordering = ("name",)