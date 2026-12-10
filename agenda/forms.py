from django import forms
from .models import Event


class EventForm(forms.ModelForm):
    title = forms.CharField(max_length=200, required=True)
    data = forms.DateField(required=True, attrs={'type': 'text', 'class': 'form-control', 'placeholder': 'YYYY-MM-DD HH:MM:SS'})
    capacity = forms.IntegerField(min_value=1, required=True)
    is_online = forms.BooleanField(required=False)
    link = forms.URLField(required=False)  

    class Meta:
        model = Event
        fields = ['title', 'data', 'capacity', 'is_online', 'link']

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

