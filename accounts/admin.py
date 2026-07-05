from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

class CustomUserAdmin(UserAdmin):
    """
    Administration configuration for CustomUser model.
    """
    model = CustomUser
    
    # Define fields to display in lists
    list_display = ('email', 'full_name', 'phone_number', 'is_verified', 'is_staff', 'is_active')
    list_filter = ('is_verified', 'is_staff', 'is_active')
    
    # Configure edit forms
    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Personal Info', {'fields': ('full_name', 'phone_number', 'profile_picture')}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'is_verified', 'groups', 'user_permissions')}),
        ('Important Dates', {'fields': ('last_login', 'date_joined')}),
    )
    
    # Configure add forms
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'full_name', 'phone_number', 'password', 'confirm_password'),
        }),
    )
    
    search_fields = ('email', 'full_name', 'phone_number')
    ordering = ('email',)

# Register model
admin.site.register(CustomUser, CustomUserAdmin)
