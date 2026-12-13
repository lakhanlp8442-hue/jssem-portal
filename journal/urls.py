from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('about/', views.about_view, name='about'),
    path('articles/', views.articles_view, name='articles'),
    path('archive/', views.archive_view, name='archive'),
    path('editorial-board/', views.editorial_board_view, name='editorial_board'),
    path('editor-policy/', views.editor_policy_view, name='editor_policy'),
    path('guidelines/', views.guidelines_view, name='guidelines'),
    path('article/<int:pk>/', views.article_detail_view, name='article_detail'),
]