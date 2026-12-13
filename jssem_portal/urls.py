from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('jssem-admin-desk/', admin.site.urls),
    path('', include('journal.urls')),
    path('accounts/', include('accounts.urls')),
    path('submissions/', include('submissions.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)