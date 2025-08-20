from django.contrib import admin
from .models import DimTempo, DimFavorecido, DimOrgao, DimTipoDespesa, DimProgramaGoverno, FatoDespesa

admin.site.register(DimTempo)
admin.site.register(DimFavorecido)
admin.site.register(DimOrgao)
admin.site.register(DimTipoDespesa)
admin.site.register(DimProgramaGoverno)
admin.site.register(FatoDespesa)
