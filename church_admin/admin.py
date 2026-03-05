from django.contrib import admin
from .models import Marriage,SignOfConsent,MarriageAdvertisement,KettuKuri

@admin.register(Marriage)
class MarriageAdmin(admin.ModelAdmin):
    list_display = ("groom_name","krama_number", "bride_name", "marriage_date", "marriage_place","vaidh_name")
    list_filter = ("marriage_place", "marriage_date")
    search_fields = ("groom_name", "bride_name", "vaidh_name","marriage_date")


@admin.register(SignOfConsent)
class SignOfConsentAdmin(admin.ModelAdmin):
    list_display = ("bride_or_groom_name","date", "church_name", "father_name")
    list_filter = ("date", "place")
    search_fields = ("father_name", "bride_or_groom_name", "house_name","father_parent_name","mother_parent_name")


@admin.register(MarriageAdvertisement)
class MarriageAdvertisementAdmin(admin.ModelAdmin):
    list_display = ("bride_or_groom_name","date", "church_name", "father_name")
    list_filter = ("date", "place")
    search_fields = ("father_name", "bride_or_groom_name", "house_name","father_parent_name","mother_parent_name")


@admin.register(KettuKuri)
class KettuKuriAdmin(admin.ModelAdmin):
    list_display = ("bride_or_groom_name","date", "church_name", "father_name")
    list_filter = ("date", "place")
    search_fields = ("father_name", "bride_or_groom_name", "house_name","father_parent_name","mother_parent_name")

