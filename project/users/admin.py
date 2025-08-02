from django.contrib import admin

from .models import UserProfile

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'age', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('first_name', 'last_name', 'status')
    ordering = ('-created_at',)
    list_editable = ('status',)

admin.site.site_header = "User Management Admin"
admin.site.site_title = "User Admin Portal"
admin.site.index_title = "Welcome to the User Admin Dashboard"
