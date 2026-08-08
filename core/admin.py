from django.contrib import admin

from core.models import Enquiry


@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = ("name", "company", "phone", "service", "city", "created_at", "handled")
    list_filter = ("handled", "service", "created_at")
    search_fields = ("name", "company", "email", "phone", "message")
    list_editable = ("handled",)
    date_hierarchy = "created_at"
    readonly_fields = ("created_at",)


admin.site.site_header = "Maharashtra Gas Solutions"
admin.site.site_title = "MGS admin"
admin.site.index_title = "Website administration"
