from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.http import HttpResponse


def robots_txt(request):
    content = (
        "User-agent: *\n"
        "Allow: /\n"
        "Disallow: /jssem-admin-desk/\n"
        "Sitemap: https://ijssemresearch.com/sitemap.xml\n"
    )
    return HttpResponse(content, content_type="text/plain")


def sitemap_xml(request):
    base = "https://ijssemresearch.com"
    pages = [
        "/",
        "/editorial-board/",
        "/subject-experts/",
    ]
    urls = "".join(
        f"<url><loc>{base}{page}</loc><changefreq>weekly</changefreq><priority>0.8</priority></url>"
        for page in pages
    )
    content = (
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        f"{urls}"
        "</urlset>"
    )
    return HttpResponse(content, content_type="application/xml")


urlpatterns = [
    path('jssem-admin-desk/', admin.site.urls),
    path('robots.txt', robots_txt),
    path('sitemap.xml', sitemap_xml),
    path('', include('journal.urls')),
    path('accounts/', include('accounts.urls')),
    path('submissions/', include('submissions.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)