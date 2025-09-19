from django.urls import path
from . import views

urlpatterns = [
    path('', views.BlogListView.as_view(), name='blog_list'),
    path('add_blog_comment/', views.add_blog_comment, name='add_comment'),
    path('like-comment/<int:comment_id>/', views.like_comment, name='like_comment'),
    path('<pk>/', views.BlogDetailView.as_view(), name='blog_detail'),
]
