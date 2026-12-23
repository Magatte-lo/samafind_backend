from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages as django_messages
from django.urls import reverse
from django.views.decorators.http import require_http_methods

from qrcodes.models import QRCode
from messaging.models import Conversation, Message
from notifications.models import Notification

from .forms import PublicReportForm
from .models import RecoveryReport


def _get_active_qr(token):
    qr = get_object_or_404(QRCode, unique_token=token)
    if qr.status != QRCode.STATUS_ACTIVE:
        return None
    return qr


@require_http_methods(["GET"])
def public_profile_view(request, token):
    """GET /p/<token>/ — page publique du propriétaire + formulaire de signalement."""
    qr = _get_active_qr(token)
    if qr is None:
        return render(request, 'public/qr_revoked.html', status=410)

    profile = qr.user.public_profile
    form = PublicReportForm()

    return render(request, 'public/public_profile.html', {
        'qr': qr,
        'owner': qr.user,
        'profile': profile,
        'form': form,
    })


@require_http_methods(["POST"])
def public_report_view(request, token):
    """POST /p/<token>/report/ — traite le formulaire de signalement."""
    qr = _get_active_qr(token)
    if qr is None:
        return render(request, 'public/qr_revoked.html', status=410)

    form = PublicReportForm(request.POST)
    if not form.is_valid():
        profile = qr.user.public_profile
        return render(request, 'public/public_profile.html', {
            'qr': qr,
            'owner': qr.user,
            'profile': profile,
            'form': form,
        }, status=400)

    report = form.save(commit=False)
    report.owner = qr.user
    report.qr_code = qr
    report.save()

    # Crée la conversation + premier message du finder
    conversation = Conversation.objects.create(recovery_report=report)
    Message.objects.create(
        conversation=conversation,
        sender=None,
        is_from_finder=True,
        content=report.message or f"J'ai retrouvé un objet ({report.get_object_category_display()}).",
    )

    # Notifie le propriétaire
    Notification.objects.create(
        user=qr.user,
        title=f"Nouvel objet retrouvé : {report.get_object_category_display()}",
        content=(
            f"{report.finder_name or 'Quelqu\'un'} a retrouvé un objet "
            f"et souhaite vous contacter. Consultez la conversation."
        ),
    )

    django_messages.success(request, "Signalement envoyé. Vous pouvez maintenant discuter avec le propriétaire.")
    return redirect(reverse('public_conversation', kwargs={'token': token, 'report_id': report.id}))


@require_http_methods(["GET", "POST"])
def public_conversation_view(request, token, report_id):
    """GET/POST /p/<token>/conversation/<report_id>/ — messagerie anonyme côté finder."""
    qr = _get_active_qr(token)
    if qr is None:
        return render(request, 'public/qr_revoked.html', status=410)

    report = get_object_or_404(RecoveryReport, pk=report_id, qr_code=qr)
    conversation = report.conversation

    if request.method == 'POST':
        content = (request.POST.get('content') or '').strip()
        if content:
            Message.objects.create(
                conversation=conversation,
                sender=None,
                is_from_finder=True,
                content=content,
            )
        return redirect(reverse('public_conversation', kwargs={'token': token, 'report_id': report.id}))

    # Marque les messages du propriétaire comme lus par le finder
    conversation.messages.filter(is_from_finder=False, is_read=False).update(is_read=True)

    return render(request, 'public/public_conversation.html', {
        'qr': qr,
        'report': report,
        'conversation': conversation,
        'messages': conversation.messages.all(),
    })