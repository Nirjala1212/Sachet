from django.contrib import admin
from .models import TrustedContact


@admin.register(TrustedContact)
class TrustedContactAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'user',
        'phone_number',
        'relationship',
        'is_primary',
        'created_at'
    )

    search_fields = (
        'name',
        'phone_number',
        'email',
        'user__username'
    )

    list_filter = (
        'is_primary',
        'relationship',
        'created_at'
    )

    readonly_fields = (
        'created_at',
        'updated_at'
    )