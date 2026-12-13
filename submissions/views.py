from datetime import date
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import IntegrityError
from accounts.models import UserProfile
from journal.models import Volume, Issue, PublishedArticle
from .models import ManuscriptSubmission


@login_required
def submit_paper_view(request):
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        abstract = request.POST.get('abstract', '').strip()
        keywords = request.POST.get('keywords', '').strip()
        discipline = request.POST.get('discipline', 'science')
        co_authors = request.POST.get('co_authors', '').strip()
        manuscript_file = request.FILES.get('manuscript_file')

        if not manuscript_file:
            messages.error(request, 'Please upload your manuscript file (PDF/DOC/DOCX).')
            return redirect('submit_paper')

        sub = ManuscriptSubmission(
            author=request.user,
            title=title,
            abstract=abstract,
            keywords=keywords,
            discipline=discipline,
            co_authors=co_authors,
            manuscript_file=manuscript_file
        )
        try:
            sub.full_clean()
            sub.save()
            messages.success(request, 'Manuscript submitted successfully.')
            return redirect('author_dashboard')
        except Exception as e:
            messages.error(request, f'Validation error: {e}')
            return redirect('submit_paper')

    return render(request, 'submissions/submit_paper.html')


@login_required
def author_dashboard(request):
    if request.method == 'POST':
        sub_id = request.POST.get('submission_id')
        revised_file = request.FILES.get('revised_file')
        sub = get_object_or_404(ManuscriptSubmission, id=sub_id, author=request.user, is_deleted=False)

        if revised_file:
            sub.manuscript_file = revised_file
            sub.status = 'submitted'
            try:
                sub.full_clean()
                sub.save()
                messages.success(request, f'Revised manuscript uploaded for #{sub.id}.')
            except Exception as e:
                messages.error(request, f'File error: {e}')
        return redirect('author_dashboard')

    my_submissions = ManuscriptSubmission.objects.filter(author=request.user, is_deleted=False)
    return render(request, 'submissions/author_dashboard.html', {'submissions': my_submissions})


@login_required
def reviewer_dashboard(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    if profile.role != 'reviewer' and not request.user.is_superuser:
        return redirect('dashboard')
    return render(request, 'submissions/reviewer_dashboard.html')


@login_required
def editor_dashboard(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    if profile.role != 'editor' and not request.user.is_superuser:
        messages.error(request, 'Access restricted to Editor / Admin only.')
        return redirect('dashboard')

    submissions = ManuscriptSubmission.objects.filter(is_deleted=False).select_related('author', 'published_record')
    reviewers = UserProfile.objects.filter(role='reviewer')

    if request.method == 'POST':
        sub_id = request.POST.get('submission_id')
        new_status = request.POST.get('status')
        expert_note = request.POST.get('assigned_expert_note', '').strip()
        remarks = request.POST.get('editor_remarks', '').strip()
        doi_input = request.POST.get('doi', '').strip()

        sub = get_object_or_404(ManuscriptSubmission, id=sub_id, is_deleted=False)
        if new_status:
            sub.status = new_status
        sub.assigned_expert_note = expert_note
        sub.editor_remarks = remarks
        sub.save()

        author_full_name = sub.author.get_full_name() or sub.author.username
        all_authors = f"{author_full_name}, {sub.co_authors}" if sub.co_authors else author_full_name

        existing_article = PublishedArticle.objects.filter(submission=sub).first()

        if sub.status == 'published':
            current_issue = Issue.objects.filter(is_current=True).first()
            if not current_issue:
                today = date.today()
                vol, _ = Volume.objects.get_or_create(
                    volume_number=1,
                    defaults={'year': today.year, 'is_active': True}
                )
                current_issue, _ = Issue.objects.get_or_create(
                    volume=vol,
                    issue_number=today.month,
                    defaults={'month_name': today.strftime('%B'), 'is_current': True}
                )
                if not current_issue.is_current:
                    current_issue.is_current = True
                    current_issue.save()

            author_affiliation = ''
            if hasattr(sub.author, 'profile') and sub.author.profile.affiliation:
                author_affiliation = sub.author.profile.affiliation

            try:
                if not existing_article:
                    PublishedArticle.objects.create(
                        submission=sub,
                        issue=current_issue,
                        title=sub.title,
                        authors=all_authors,
                        affiliation=author_affiliation,
                        discipline=sub.discipline,
                        abstract=sub.abstract,
                        keywords=sub.keywords,
                        doi=doi_input if doi_input else None,
                        pdf_file=sub.manuscript_file,
                        is_deleted=False,
                    )
                else:
                    existing_article.issue = current_issue
                    existing_article.title = sub.title
                    existing_article.authors = all_authors
                    existing_article.discipline = sub.discipline
                    existing_article.abstract = sub.abstract
                    existing_article.keywords = sub.keywords
                    existing_article.pdf_file = sub.manuscript_file
                    if doi_input:
                        existing_article.doi = doi_input
                    existing_article.is_deleted = False
                    existing_article.save()

                messages.success(request, f'"{sub.title}" is now PUBLISHED and live on the website!')
            except IntegrityError:
                messages.error(request, 'This DOI is already assigned to another article. Please enter a unique DOI.')
        else:
            if existing_article and not existing_article.is_deleted:
                existing_article.is_deleted = True
                existing_article.save()
                messages.warning(request, f'"{sub.title}" has been unpublished and hidden from public pages.')
            else:
                messages.success(request, 'Manuscript status updated successfully.')

        return redirect('editor_dashboard')

    return render(request, 'submissions/editor_dashboard.html', {
        'submissions': submissions,
        'reviewers': reviewers,
    })