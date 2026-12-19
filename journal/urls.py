from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('about/', views.about_view, name='about'),
    path('articles/', views.articles_view, name='articles'),
    path('archive/', views.archive_view, name='archive'),
    path('editorial-board/', views.editorial_board_view, name='editorial_board'),
    path('subject-experts/', views.subject_experts_view, name='subject_experts'),
    path('english-editing/', views.english_editing_view, name='english_editing'),
    path('editor-policy/', views.editor_policy_view, name='editor_policy'),
    path('guidelines/', views.guidelines_view, name='guidelines'),
    path('author-guidelines/', views.author_guidelines_view, name='author_guidelines'),
    path('contact-us/', views.contact_view, name='contact'),
    path('publication-ethics/', views.publication_ethics_view, name='publication_ethics'),
    path('peer-review-process/', views.peer_review_view, name='peer_review'),
    path('plagiarism-policy/', views.plagiarism_policy_view, name='plagiarism_policy'),
    path('open-access-policy/', views.open_access_policy_view, name='open_access_policy'),
    path('publication-charges/', views.publication_charges_view, name='publication_charges'),
    path('article/<int:pk>/', views.article_detail_view, name='article_detail'),
]