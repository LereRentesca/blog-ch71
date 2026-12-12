from django.urls import path
from .views import (
    PostListView,
    PostDetailView,
    PostCreateView,
    PostUpdateView,
    PostDeleteView,
    PostArchivedListView,
    PostDraftListView,
)

urlpatterns = [
    path("list/", PostListView.as_view(), name="post_list"),
    path("drafts/", PostDraftListView.as_view(), name="post_drafts"),
    path("archived/", PostArchivedListView.as_view(), name="post_archived"),
    path("<int:pk>/", PostDetailView.as_view(), name="post_detail"),
    path("new/", PostCreateView.as_view(), name="post_new"),
    path("edit/<int:pk>/", PostUpdateView.as_view(), name= "post_edit"),
    path("delete/<int:pk>/", PostDeleteView.as_view(), name="post_delete"),
]

"""
ListView: SELECT * FROM posts_post -> Return all records from the table
DetailView: SELECT * FROM posts_post WHERE id = ? -> Return a single record from the id
    sent on the url (endpoint) -> localhost:8000/posts/1/
CreateView: INSERT INTO posts_post (title, subtitle, ...) VALUES ("","","", ...)
UpdateView: UPDATE posts_post SET column1 = value1, column2 = value2, ...
            WHERE id = ?
DeleteView: DELETE FROM posts_post WHERE id = ?
"""