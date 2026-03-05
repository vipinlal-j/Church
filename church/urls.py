
from django.contrib import admin
from django.urls import path,include,re_path
from django.conf import settings
from django.conf.urls.static import static
from django.conf.urls import handler404
from django.views.static import serve

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('church_user.urls')),
    path('api/', include('church_DB.urls')),
    path('church-admin/',include('church_admin.urls')),
    path('church-db/',include('church_DB.urls')),
    re_path(r'^serviceworker\.js$', serve, {'document_root': settings.STATIC_ROOT, 'path': 'js/serviceworker.js'}),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

handler404 = 'church_user.views.custom_404'