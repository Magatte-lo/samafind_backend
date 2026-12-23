import io
import qrcode
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.pdfgen import canvas


def generate_qr_png(data: str, box_size: int = 10) -> bytes:
    """Génère un QR code PNG en mémoire (bytes)."""
    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=box_size,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    buffer = io.BytesIO()
    img.save(buffer, format="PNG")
    return buffer.getvalue()


def generate_qr_pdf(data: str, owner_name: str) -> bytes:
    """Génère un PDF A4 contenant le QR code + instructions."""
    png_bytes = generate_qr_png(data, box_size=8)

    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4

    # Titre
    c.setFont("Helvetica-Bold", 24)
    c.setFillColorRGB(0.1, 0.23, 0.56)  # bleu royal
    c.drawCentredString(width / 2, height - 3 * cm, "SamaFind")

    c.setFont("Helvetica", 14)
    c.setFillColorRGB(0, 0, 0)
    c.drawCentredString(width / 2, height - 4 * cm, "Scanne. Trouve. Récupère.")

    # Nom du propriétaire
    c.setFont("Helvetica-Bold", 12)
    c.drawCentredString(width / 2, height - 6 * cm, f"Propriétaire : {owner_name}")

    # Image du QR
    img_buffer = io.BytesIO(png_bytes)
    from reportlab.platypus import Image as RLImage
    img = RLImage(img_buffer, width=10 * cm, height=10 * cm)
    img.drawOn(c, (width - 10 * cm) / 2, height - 17 * cm)

    # Instructions
    c.setFont("Helvetica", 11)
    c.drawCentredString(width / 2, 5 * cm, "Merci d'avoir retrouvé cet objet.")
    c.drawCentredString(width / 2, 4 * cm, "Scannez ce QR code avec votre téléphone")
    c.drawCentredString(width / 2, 3 * cm, "pour contacter le propriétaire.")
    c.setFont("Helvetica-Oblique", 9)
    c.drawCentredString(width / 2, 2 * cm, "Application SamaFind — samafind.sn")

    c.showPage()
    c.save()
    return buffer.getvalue()