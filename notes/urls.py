from django.urls import path

from .views import (
    CategoryCreateView,
    CategoryListView,
    NoteCreateView,
    NoteDeleteView,
    NoteListView,
    NoteUpdateView,
    SignUpView,
)

urlpatterns = [
    path('', NoteListView.as_view(), name='note_list'),
    path('notes/create/', NoteCreateView.as_view(), name='note_create'),
    path('notes/<int:pk>/edit/', NoteUpdateView.as_view(), name='note_edit'),
    path('notes/<int:pk>/delete/', NoteDeleteView.as_view(), name='note_delete'),
    path('categories/', CategoryListView.as_view(), name='category_list'),
    path('categories/create/', CategoryCreateView.as_view(), name='category_create'),
    path('signup/', SignUpView.as_view(), name='signup'),
]
