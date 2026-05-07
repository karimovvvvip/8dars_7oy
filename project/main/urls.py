from django.urls import path
from .views import (adversting, ad_detail,
                    ad_by_category, ad_create,
                    ad_update, ad_delete,create_comment,
                    update_comment, delete_comment, add_bookmark)

urlpatterns = [
    path('', adversting, name='ad'),
    path('ads/<int:pk>/', ad_detail, name='ad_detail'),
    path('ads/<int:pk>/update/', ad_update, name='ad_update'),
    path('ads/<int:pk>/delete/', ad_delete, name='ad_delete'),
    path('ads/create/', ad_create, name='ad_create'),
    path('categories/<int:category_id>/', ad_by_category, name='ad_by_category'),
    path('ads/<int:ad_id>/comment/', create_comment, name='create_comment'),
    path('ads/<int:ad_id>/comment/<int:comment_id>/update/', update_comment, name='update_comment'),
    path('ads/<int:ad_id>/comment/<int:comment_id>/delete/', delete_comment, name='delete_comment'),
    path('ads/<int:ad_id>/bookmark/add/', add_bookmark, name='add_bookmark'),]