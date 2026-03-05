
from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('',views.admin_login,name="admin_login"),
    path('home',views.house,name="admin_home"),
    path('house-mambers/<int:pk>',views.members,name="members"),
    path('marriage-registration',views.marriage,name="marriage"),
    path('certificate',views.apply_certificate,name="apply_certificate"),
    path('save-marriage-form/', views.save_marriage_form, name="save_marriage_form"),
    path('marriage-certification',views.marriage_certification,name="marriage_certification"),
    path('marriage-certification/marriage-details/<int:pk>',views.marriage_details,name="marriage_certification"),
    path('generate_marriage_certificate/<int:marriage_id>/', views.generate_marriage_certificate, name='generate_marriage_certificate'),
    path("export/", views.export_to_excel, name="export_to_excel"),
    path("export-parish/", views.export_parish_to_excel, name="export_parish_to_excel"),
    path("export-house-details/<int:pk>", views.export_house_details_to_excel, name="export_house_details_to_excel"),
    path("all-donations", views.donations, name="donations"),
    path("sign-of-consent", views.sign_of_consent_view, name="sign_of_consent"),
    path('generate_sign_of_consent/<int:soc_id>/', views.generate_sign_of_consent, name='generate_sign_of_consent'),
    path("marriage_advertisement", views.marriage_advertisement_view, name="marriage_advertisement"),
    path('generate_marriageadvertisement/<int:ma_id>/', views.generate_marriageadvertisement, name='generate_marriageadvertisement'),
    path("kettu_kkuri", views.kettu_kkuri_view, name="kettu_kkuri"),
    path('generate_kettu_kkuri/<int:kk_id>/', views.generate_kettu_kkuri, name='generate_kettu_kkuri'),

]

