from django.urls import path
from . import views

urlpatterns = [
    path('submit/', views.submit_paper_view, name='submit_paper'),
    path('author-dashboard/', views.author_dashboard, name='author_dashboard'),
    path('reviewer-dashboard/', views.reviewer_dashboard, name='reviewer_dashboard'),
    path('editor-dashboard/', views.editor_dashboard, name='editor_dashboard'),
]