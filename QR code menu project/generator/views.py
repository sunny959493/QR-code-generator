from django.shortcuts import render
import qrcode
from .forms import QRform

from io import BytesIO
import base64


def generate(request):
    qr_image_base64 = None
    if request.method == 'POST':
        form = QRform(request.POST)
        qr_image_base64 = None
        if form.is_valid():
            restaurant_name=form.cleaned_data['restaurant_name']
            image_url=form.cleaned_data['image_url']

            qr = qrcode.QRCode(version=1, box_size=10, border=5)
            qr.add_data(image_url)
            qr.make(fit=True)
            img = qr.make_image(fill_color="black", back_color="white")

            buffer = BytesIO()
            img.save(buffer, format="PNG")
            qr_image_base64 = base64.b64encode(buffer.getvalue()).decode()

    else:
        form=QRform()
    
    return render(request, 'home.html', {
        "form": form,
        "qr_image_base64": qr_image_base64
    })
