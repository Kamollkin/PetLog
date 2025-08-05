from django.contrib import admin
from .models import CustomUser, Pet
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

class CustomUserAdmin(BaseUserAdmin):
    model = CustomUser
    list_display = ('email', 'first_name', 'last_name', 'role', 'is_staff')
    list_filter = ('role', 'is_staff', 'is_superuser')
    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Personal info', {'fields': ('first_name', 'last_name', 'role')}),
        ('Permissions', {'fields': ('is_staff', 'is_active', 'is_superuser', 'groups', 'user_permissions')}),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'first_name', 'last_name', 'role', 'password1', 'password2', 'is_staff', 'is_active')}
        ),
    )
    search_fields = ('email', 'first_name', 'last_name')
    ordering = ('email',)


class PetAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'type', 'birth_date', 'owner', 'created_at')
    list_filter = ('type', 'birth_date')
    search_fields = ('name', 'owner__email')


admin.site.register(CustomUser, CustomUserAdmin)
admin.site.register(Pet, PetAdmin)