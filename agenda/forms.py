from django import forms
from .models import Event


class EventForm(forms.ModelForm):
    title = forms.CharField(max_length=200, required=True)
    data = forms.DateField(
    required=True,
    widget=forms.DateInput(format='%Y-%m-%d', attrs={'type': 'date', 'class': 'form-control'}),
)
    capacity = forms.IntegerField(min_value=1, required=True)
    is_online = forms.BooleanField(required=False)
    link = forms.URLField(required=False)  

    class Meta:
        model = Event
        fields = ['title', 'data', 'capacity', 'is_online', 'link']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['data'].widget.attrs.update({'class': 'form-control', 'placeholder': 'YYYY-MM-DD HH:MM:SS'})
        self.fields['capacity'].widget.attrs.update({'class': 'form-control'})
        self.fields['is_online'].widget.attrs.update({'class': 'form-check-input'})
        self.fields['link'].widget.attrs.update({'class': 'form-control'})

    def clean_title(self):
        title = self.cleaned_data.get('title')
        if title:
            return title.strip()  
        return title

    def clean(self):
        cleaned_data = super().clean()
        is_online = cleaned_data.get('is_online')
        link = cleaned_data.get('link')

        if is_online and not link:
            self.add_error('link', 'O campo link é obrigatório quando o evento é online.')

