from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Message, Announcement, ProgressReport

@login_required
def messages_view(request):
    messages = Message.objects.filter(recipient=request.user)
    return render(request, 'collaboration/messages.html', {'messages': messages})

@login_required
def announcements_view(request):
    announcements = Announcement.objects.filter(audience__in=['all', request.user.user_type])
    return render(request, 'collaboration/announcements.html', {'announcements': announcements})

@login_required
def reports_view(request):
    reports = ProgressReport.objects.all()
    return render(request, 'collaboration/reports.html', {'reports': reports})