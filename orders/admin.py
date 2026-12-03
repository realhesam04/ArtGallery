from django.contrib import admin


from django.contrib import admin
from .models import CommissionRequest


@admin.register(CommissionRequest)
class CommissionRequestAdmin(admin.ModelAdmin):
    list_display = (
        'customer_name',
        'phone',
        'budget',
        'status',
        'created_at',
    )

    list_filter = ('status', 'created_at')
    search_fields = (
        'customer_name',
        'phone',
        'email',
    )

    readonly_fields = ('created_at', 'updated_at')

    list_editable = ('status',)

    ordering = ('-created_at',)
