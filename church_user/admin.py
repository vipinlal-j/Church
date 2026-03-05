from django.contrib import admin
from django.core.files.storage import default_storage
from .models import announcements,gallery,Donation,donation_trans,form_announcements, Nercha, NerchaTrans

admin.site.register(announcements)
admin.site.register(form_announcements)

@admin.register(gallery)
class GalleryAdmin(admin.ModelAdmin):
    actions = ['delete_all_images']

    def delete_all_images(self, request, queryset):
        # Iterate through all selected items and delete their images
        for gallery in queryset:
            if gallery.img:
                # Delete the image file from the file system
                if default_storage.exists(gallery.img.name):
                    default_storage.delete(gallery.img.name)
        # Delete the selected gallery instances from the database
        queryset.delete()

    delete_all_images.short_description = "Delete selected galleries and their images"


admin.site.register(Donation)

class DonationTransactionAdmin(admin.ModelAdmin):
    list_display = ('razorpay_payment_id','donation','donor_name', 'donor_email', 'amount', 'date', 'payment_status', )
    search_fields = ('donor_name', 'donor_email')
    list_filter = ('payment_status', 'date')

admin.site.register(donation_trans, DonationTransactionAdmin)
admin.site.register(Nercha)


