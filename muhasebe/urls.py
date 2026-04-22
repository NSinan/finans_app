from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),

    path('islem-ekle/', views.islem_ekle, name='islem_ekle'),
    path('islemler/', views.islemler, name='islemler'),

    # 🔥 BUNLAR EKSİK SENDE
    path('islem-duzenle/<int:id>/', views.islem_duzenle, name='islem_duzenle'),
    path('islem-sil/<int:id>/', views.islem_sil, name='islem_sil'),

    path('kategori-getir/', views.kategori_getir, name='kategori_getir'),
]
path('', views.dashboard, name='dashboard'),