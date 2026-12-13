from django.urls import path
from . import views

app_name = 'journal'

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('editorial-board/', views.editorial_board, name='editorial_board'),
    path('subject-experts/', views.subject_experts, name='subject_experts'),
    path('author-guidelines/', views.author_guidelines, name='author_guidelines'),
    path('articles/', views.articles, name='articles'),
    path('articles/<int:pk>/', views.article_detail, name='article_detail'),
    path('contact/', views.contact, name='contact'),
]