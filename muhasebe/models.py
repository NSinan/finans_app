from django.db import models
from datetime import timedelta
from django.contrib.humanize.templatetags.humanize import intcomma


class AnaKategori(models.Model):
    ad = models.CharField(max_length=50)

    def __str__(self):
        return self.ad


class Kategori(models.Model):
    ad = models.CharField(max_length=50)
    ana_kategori = models.ForeignKey(AnaKategori, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.ana_kategori} - {self.ad}"


class Hesap(models.Model):
    ad = models.CharField(max_length=50)

    def __str__(self):
        return self.ad


class Islem(models.Model):
    TIP_SECENEKLERI = [
        ('gelir', 'Gelir'),
        ('gider', 'Gider'),
    ]

    tip = models.CharField(max_length=10, choices=TIP_SECENEKLERI)

    kategori = models.ForeignKey(Kategori, on_delete=models.SET_NULL, null=True)

    hesap = models.ForeignKey(
        Hesap,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    tutar = models.DecimalField(max_digits=12, decimal_places=2)

    tarih = models.DateField()

    vade = models.DateField(blank=True, null=True)

    aciklama = models.TextField(blank=True, null=True)
    kaynak = models.CharField(max_length=50, blank=True, null=True)

    def save(self, *args, **kwargs):
        # 🔥 tutar string geldiyse temizle
        if isinstance(self.tutar, str):
            self.tutar = self.tutar.replace('.', '').replace(',', '')

        # 🔥 vade yoksa otomatik
        if not self.vade and self.tarih:
            self.vade = self.tarih + timedelta(days=20)

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.tarih} | {self.kategori} | {intcomma(self.tutar)}"