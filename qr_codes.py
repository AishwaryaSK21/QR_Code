import qrcode 
from PIL import Image

qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4,
)
qr.add_data('https://www.youtube.com/@ACTETechnologiesBangalore')
qr.make(fit=True)
img = qr.make_image(fill_color="blue", back_color="white")
img.save("ACTE_Banglore_web.png")