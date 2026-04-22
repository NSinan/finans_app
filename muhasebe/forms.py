from django import forms
from .models import Islem


class IslemForm(forms.ModelForm):
    class Meta:
        model = Islem
        fields = '__all__'

        widgets = {
            'tarih': forms.DateInput(attrs={
                'type': 'date',
                'class': 'form-control'
            }),
            'vade': forms.DateInput(attrs={
                'type': 'date',
                'class': 'form-control'
            }),
            'tutar': forms.TextInput(attrs={
                'class': 'form-control',
                'style': 'text-align:right;'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields:
            if 'class' not in self.fields[field].widget.attrs:
                self.fields[field].widget.attrs['class'] = 'form-control'

    def clean_tutar(self):
        tutar = self.cleaned_data.get('tutar')

        # string gelirse temizle (333.333 gibi)
        if isinstance(tutar, str):
            tutar = tutar.replace('.', '').replace(',', '')

        return tutar