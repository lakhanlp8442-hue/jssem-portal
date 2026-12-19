from django.shortcuts import render, get_object_or_404
from django.db.models import Q, Count
from .models import Volume, Issue, PublishedArticle


def home_view(request):
    current_issue = Issue.objects.filter(is_current=True).first()
    articles = PublishedArticle.objects.filter(issue=current_issue, is_deleted=False) if current_issue else []
    return render(request, 'home.html', {
        'current_issue': current_issue,
        'articles': articles,
    })


def about_view(request):
    return render(request, 'journal/about.html')


def articles_view(request):
    discipline = request.GET.get('discipline', '').strip()
    issue_id = request.GET.get('issue', '').strip()
    articles = PublishedArticle.objects.filter(is_deleted=False)
    selected_issue = None

    if discipline:
        articles = articles.filter(discipline=discipline)
    if issue_id.isdigit():
        selected_issue = Issue.objects.filter(pk=int(issue_id)).first()
        if selected_issue:
            articles = articles.filter(issue=selected_issue)

    return render(request, 'journal/articles.html', {
        'articles': articles,
        'selected_discipline': discipline,
        'selected_issue': selected_issue,
    })


def archive_view(request):
    query = request.GET.get('q', '').strip()
    volumes = Volume.objects.prefetch_related('issues').all()
    articles = PublishedArticle.objects.filter(is_deleted=False)

    if query:
        articles = articles.filter(
            Q(title__icontains=query) |
            Q(authors__icontains=query) |
            Q(keywords__icontains=query) |
            Q(doi__icontains=query)
        )

    issue_counts = dict(
        PublishedArticle.objects.filter(is_deleted=False)
        .values_list('issue_id')
        .annotate(total=Count('id'))
    )

    return render(request, 'journal/archive.html', {
        'volumes': volumes,
        'articles': articles,
        'query': query,
        'issue_counts': issue_counts,
    })


def editorial_board_view(request):
    return render(request, 'journal/editorial_board.html')


def subject_experts_view(request):
    return render(request, 'journal/subject_experts.html')


def english_editing_view(request):
    return render(request, 'journal/english_editing.html')


def editor_policy_view(request):
    return render(request, 'journal/editor_policy.html')


def guidelines_view(request):
    return render(request, 'journal/guidelines.html')


def author_guidelines_view(request):
    return render(request, 'journal/author_guidelines.html')


def publication_ethics_view(request):
    return render(request, 'journal/publication_ethics.html')


def peer_review_view(request):
    return render(request, 'journal/peer_review.html')


def plagiarism_policy_view(request):
    return render(request, 'journal/plagiarism_policy.html')


def open_access_policy_view(request):
    return render(request, 'journal/open_access_policy.html')


def publication_charges_view(request):
    return render(request, 'journal/publication_charges.html')


def article_detail_view(request, pk):
    article = get_object_or_404(PublishedArticle, pk=pk, is_deleted=False)
    return render(request, 'journal/article_detail.html', {'article': article})


def contact_view(request):
    return render(request, 'journal/contact.html')
