from django.shortcuts import render, redirect, get_object_or_404
from .forms import IslemForm
from .models import Islem

# ➕ EKLE
def islem_ekle(request):
    if request.method == 'POST':
        form = IslemForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('islemler')
    else:
        form = IslemForm()

    return render(request, 'islem_ekle.html', {'form': form})


# 📋 LİSTE
def islemler(request):
    veriler = Islem.objects.all().order_by('-tarih')
    return render(request, 'islemler.html', {'veriler': veriler})


# ✏️ DÜZENLE
def islem_duzenle(request, id):
    veri = get_object_or_404(Islem, id=id)

    if request.method == 'POST':
        form = IslemForm(request.POST, instance=veri)
        if form.is_valid():
            form.save()
            return redirect('islemler')
    else:
        form = IslemForm(instance=veri)

    return render(request, 'islem_ekle.html', {'form': form})


# 🗑️ SİL
def islem_sil(request, id):
    veri = get_object_or_404(Islem, id=id)
    veri.delete()
    return redirect('islemler')