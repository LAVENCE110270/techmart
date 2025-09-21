# authentication/admin.py
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, EmailVerificationToken, PasswordResetToken

class CustomUserAdmin(UserAdmin):
    # Fields to display in the user list
    list_display = ('email', 'username', 'first_name', 'last_name', 'is_email_verified', 'is_active', 'date_joined')
    
    # Fields you can search by
    search_fields = ('email', 'username', 'first_name', 'last_name')
    
    # Filters on the right side
    list_filter = ('is_active', 'is_staff', 'is_superuser', 'is_email_verified', 'date_joined')
    
    # Fields to show when editing a user
    fieldsets = UserAdmin.fieldsets + (
        ('Custom Fields', {
            'fields': ('is_email_verified', 'created_at', 'updated_at'),
        }),
    )
    
    # Read-only fields
    readonly_fields = ('created_at', 'updated_at', 'date_joined')

# Register the models
admin.site.register(CustomUser, CustomUserAdmin)
admin.site.register(EmailVerificationToken)
admin.site.register(PasswordResetToken)

# Customize admin site header
admin.site.site_header = "TechMart Admin"
admin.site.site_title = "TechMart Admin Portal"
admin.site.index_title = "Welcome to TechMart Administration"