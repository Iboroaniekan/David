
# Register your models here.
from django.contrib import admin
from .models import BusinessListing


@admin.register(BusinessListing)
class BusinessListingAdmin(admin.ModelAdmin):

    list_display = (
        "business_name",
        "vendor_name",
        "vendor_phone",
        "campus",
        "business_type",
        "status",
        "created_at",
    )
  

    list_filter = (
        "status",
        "campus",
        "business_type",
        "created_at",
    )

    search_fields = (
        "business_name","vendor__first_name", "vendor__last_name")

    ordering = ("-created_at",)

    actions = ["approve_listings", "reject_listings"]

    def get_readonly_fields(self, request, obj=None):
        return ("vendor",)

    def vendor_name(self, obj):
        return obj.vendor.get_full_name() or obj.vendor.username
    vendor_name.short_description = "Vendor"

    def vendor_phone(self, obj):
        return getattr(obj.vendor.profile, "phone_number", "N/A")

    actions = ["approve", "reject"]

    def approve(self, request, queryset):
        queryset.update(status="approved")

    def reject(self, request, queryset):
        queryset.update(status="rejected")