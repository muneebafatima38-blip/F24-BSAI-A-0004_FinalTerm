from django.contrib import admin
from .models import Category, Ticket

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)

@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ("title", "priority", "category", "reporter", "created_at")
    list_filter = ("priority", "category", "created_at")
    search_fields = ("title", "description", "reporter__username")
