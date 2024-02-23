from django.urls import path

from bookapp import views

urlpatterns = [
    path('', views.BookListView.as_view(), name='book-list'),
    path('books/<int:pk>/', views.BookDetailView.as_view(), name='book-detail'),
    path('books/add/', views.BookCreateView.as_view(), name='book-add'),
    path('books/<int:pk>/change/', views.BookUpdateView.as_view(), name='book-edit'),
    path('books/<int:pk>/remove/', views.BookDeleteView.as_view(), name='book-delete'),
]
