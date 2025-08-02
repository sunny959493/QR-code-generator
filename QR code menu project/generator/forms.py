from django import forms

class QRform(forms.Form):
    restaurant_name = forms.CharField(label='Restaurant name', max_length='500')
    image_url = forms.URLField(label='image URL')
