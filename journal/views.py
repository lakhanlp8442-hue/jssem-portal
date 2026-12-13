from django.shortcuts import render, get_object_or_404
from .models import Article


def home(request):
    articles = Article.objects.filter(is_published=True).order_by('-published_date')[:6]
    return render(request, 'home.html', {'articles': articles})


def about(request):
    return render(request, 'journal/about.html')


def editorial_board(request):
    return render(request, 'journal/editorial_board.html')


def subject_experts(request):
    return render(request, 'journal/subject_experts.html')


def author_guidelines(request):
    return render(request, 'journal/author_guidelines.html')


def articles(request):
    category = request.GET.get('category', '')
    qs = Article.objects.filter(is_published=True).order_by('-published_date')
    if category:
        qs = qs.filter(category=category)
    return render(request, 'journal/articles.html', {
        'articles': qs,
        'selected_category': category,
    })


def article_detail(request, pk):
    article = get_object_or_404(Article, pk=pk, is_published=True)
    return render(request, 'journal/article_detail.html', {'article': article})


def contact(request):
    return render(request, 'journal/contact.html')