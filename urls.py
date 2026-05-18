from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
#from invoices.views.invoice_pdf import invoice_pdf_view
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    path('admin/', admin.site.urls),

    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),


    path('api/accounts/', include('accounts.urls')),
    path("api/invoices/", include("invoices.urls")),
    path("api/invoices/", include("invoices.urls")),
    #path('invoice/<int:invoice_id>/pdf/', invoice_pdf_view),
    path('api/quotations/', include('quotations.urls')),
    path('api/', include('salesorder.urls')),
    path('api/', include('purchaseorder.urls')),
    path('api/', include('supplier_quotations.urls')),
    path("api/stock-summary/", include("stocksummary.urls")),
    path("api/", include("movementanalysis.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)