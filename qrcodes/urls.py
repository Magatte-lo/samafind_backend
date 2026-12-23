from django.urls import path

from .views import (
    MyQRCodeView,
    MyQRCodeDownloadPNG,
    MyQRCodeDownloadPDF,
    RevokeQRCodeView,
    RegenerateQRCodeView,
)

urlpatterns = [
    path('me/', MyQRCodeView.as_view(), name='qr_me'),
    path('me/download/png/', MyQRCodeDownloadPNG.as_view(), name='qr_png'),
    path('me/download/pdf/', MyQRCodeDownloadPDF.as_view(), name='qr_pdf'),
    path('me/revoke/', RevokeQRCodeView.as_view(), name='qr_revoke'),
    path('me/regenerate/', RegenerateQRCodeView.as_view(), name='qr_regenerate'),
]