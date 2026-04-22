from django.contrib import admin
from django.contrib.humanize.templatetags.humanize import intcomma
from .models import Islem, Hesap, Kategori, AnaKategori


admin.site.register(Hesap)
admin.site.register(Kategori)
admin.site.register(AnaKategori)


@admin.register(Islem)
class IslemAdmin(admin.ModelAdmin):
    list_display = ('tarih', 'kategori', 'formatli_tutar', 'hesap')

    def formatli_tutar(self, obj):
        return intcomma(obj.tutar)

    formatli_tutar.short_description = "Tutar"