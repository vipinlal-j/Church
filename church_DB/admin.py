from django.contrib import admin
from .models import Unit, House , HouseMember, nephew


admin.site.register(Unit)


@admin.register(House)
class HouseAdmin(admin.ModelAdmin):
    list_display = ("house_name","unit","member_type","father_name","contact_number","date_of_birth", "date_of_baptism", "stability_date", "wedding_date")
    list_filter = ("unit", "house_name","member_type")
    search_fields = ("house_name","father_name","contact_number",)


@admin.register(HouseMember)
class HouseMemberAdmin(admin.ModelAdmin):
    list_display = ("type","unit", "house", "name", "date_of_birth", "date_of_baptism", "stability_date", "wedding_date")
    list_filter = ("unit","house", "type", "gender",)
    search_fields = ("house__house_name", "name",)  # Updated to allow search by house name


    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        formfield = super().formfield_for_foreignkey(db_field, request, **kwargs)
        if db_field.name == 'house':
            if request.resolver_match.kwargs.get('object_id'):  # Editing an instance
                instance_id = request.resolver_match.kwargs['object_id']
                instance = self.model.objects.get(pk=instance_id)
                formfield.widget.attrs['data-initial-value'] = instance.house_id  # Pre-fill with the house ID
        return formfield

    class Media:
        js = ('js/admin_dynamic_filter.js',)  # Path to your JavaScript file


class NephewAdmin(admin.ModelAdmin):
    list_display = ('name', 'father_house', 'mother_house', 'father', 'mother', 'type')
    search_fields = ('name', 'father_house__house_name', 'mother_house__house_name', 'father__name', 'mother__name')

    # Optional: Add filters for house and father/mother
    list_filter = ('father_house', 'mother_house')

    class Media:
        js = ('js/dynamic_family_filter.js',)  # Inject your dynamic filter JS script

admin.site.register(nephew, NephewAdmin)

# @admin.register(InLaw)
# class InLawAdmin(admin.ModelAdmin):
#     list_display = ("name", "gender", "house", "unit")
#     list_filter = ("unit", "house__house_name","house__father_name")
#     search_fields = ("name", "house__house_name")
    
#     # Customize form fields
#     def formfield_for_foreignkey(self, db_field, request, **kwargs):
#         if db_field.name == "house":
#             if "unit" in request.GET:
#                 kwargs["queryset"] = House.objects.filter(unit_id=request.GET.get("unit"))
#         elif db_field.name == "grandfather":
#             if "house" in request.GET:
#                 kwargs["queryset"] = HouseMember.objects.filter(
#                     house_id=request.GET.get("house"),
#                     type="Father",
#                 )
#         elif db_field.name == "grandmother":
#             if "house" in request.GET:
#                 kwargs["queryset"] = HouseMember.objects.filter(
#                     house_id=request.GET.get("house"),
#                     type="Mother",
#                 )
#         return super().formfield_for_foreignkey(db_field, request, **kwargs)
    
#     class Media:
#         js = ('js/admin_dynamic_filter.js',)