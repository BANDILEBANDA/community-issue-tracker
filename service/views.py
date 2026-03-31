from django.shortcuts import render
from .models import Issue
import random

# Temporary storage (fake database)
issues = []

def index(request):
    return render(request, 'index.html')


def report_issue(request):
    if request.method == 'POST':
        issue_type = request.POST.get('issue_type')
        location = request.POST.get('location')
        description = request.POST.get('description')
        photo = request.FILES.get('photo')

        # VALIDATION
        if not issue_type or not location or not description or not photo:
            return render(request, 'report.html', {'error': 'All fields are required!'})

        # Generate reference ID
        ref = "REF" + str(random.randint(1000, 9999))

        # Save issue
        issues.append({
            'ref': ref,
            'issue_type': issue_type,
            'location': location,
            'description': description,
            'status': 'Pending'
        })

        return render(request, 'report.html', {'ref': ref})

    return render(request, 'report.html')


def track_issue(request):
    if request.method == 'POST':
        ref = request.POST.get('ref')

        if not ref:
            return render(request, 'track.html', {'error': 'Please enter a reference ID'})

        for issue in issues:
            if issue['ref'] == ref:
                return render(request, 'track.html', {'issue': issue})

        return render(request, 'track.html', {'not_found': True})

    return render(request, 'track.html')

def dashboard(request):
    total = Issue.objects.count()
    pending = Issue.objects.filter(status="Pending").count()
    resolved = Issue.objects.filter(status="Resolved").count()

    return render(request, "dashboard.html", {
        "total": total,
        "pending": pending,
        "resolved": resolved
    })