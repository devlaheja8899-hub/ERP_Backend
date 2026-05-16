# supplier_quotations/admin.py
from django.contrib import admin
from .models import *

admin.site.register(SupplierQuotation)
admin.site.register(QuotationItem)
admin.site.register(QuotationCommercialTerms)
#admin.site.register(SupplierEvaluation)
admin.site.register(SupplierPriceComparison)
admin.site.register(SupplierPriceHistory)