from django.contrib import admin
from .models import RecoveryReport


@admin.register(RecoveryReport)
class RecoveryReportAdmin(admin.ModelAdmin):
    list_display = ('id', 'owner', 'object_category', 'status', 'created_at')
    list_filter = ('status', 'object_category')
    search_fields = ('owner__email', 'finder_name', 'description')
    readonly_fields = ('id', 'created_at', 'updated_at')