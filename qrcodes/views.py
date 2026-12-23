from django.http import HttpResponse
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import QRCode
from .serializers import QRCodeSerializer
from .utils import generate_qr_png, generate_qr_pdf


class MyQRCodeView(APIView):
    """GET /api/qr/me/ — infos du QR de l'utilisateur connecté."""
    permission_classes = [IsAuthenticated]

    def get(self, request):
        qr = request.user.qr_code  # garanti par le signal post_save
        return Response(QRCodeSerializer(qr).data)


class MyQRCodeDownloadPNG(APIView):
    """GET /api/qr/me/download/png/ — télécharge le QR en PNG."""
    permission_classes = [IsAuthenticated]

    def get(self, request):
        qr = request.user.qr_code
        if qr.status != QRCode.STATUS_ACTIVE:
            return Response(
                {"detail": "QR code révoqué."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        png = generate_qr_png(qr.public_url)
        resp = HttpResponse(png, content_type="image/png")
        resp["Content-Disposition"] = f'attachment; filename="samafind-qr-{qr.unique_token}.png"'
        return resp


class MyQRCodeDownloadPDF(APIView):
    """GET /api/qr/me/download/pdf/ — télécharge le QR en PDF A4."""
    permission_classes = [IsAuthenticated]

    def get(self, request):
        qr = request.user.qr_code
        if qr.status != QRCode.STATUS_ACTIVE:
            return Response(
                {"detail": "QR code révoqué."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        owner_name = f"{request.user.first_name} {request.user.last_name}"
        pdf = generate_qr_pdf(qr.public_url, owner_name)
        resp = HttpResponse(pdf, content_type="application/pdf")
        resp["Content-Disposition"] = f'attachment; filename="samafind-qr-{qr.unique_token}.pdf"'
        return resp


class RevokeQRCodeView(APIView):
    """POST /api/qr/me/revoke/ — désactive le QR code courant."""
    permission_classes = [IsAuthenticated]

    def post(self, request):
        qr = request.user.qr_code
        qr.revoke()
        return Response(QRCodeSerializer(qr).data)


class RegenerateQRCodeView(APIView):
    """POST /api/qr/me/regenerate/ — révoque l'ancien token et en génère un nouveau."""
    permission_classes = [IsAuthenticated]

    def post(self, request):
        qr = request.user.qr_code
        qr.regenerate()
        return Response(QRCodeSerializer(qr).data)