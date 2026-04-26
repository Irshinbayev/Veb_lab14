from django.urls import path
from . import views

urlpatterns = [
    path("",                        views.home,           name="home"),
    path("products/",               views.products,       name="products"),
    path("products/<int:pk>/",      views.product_detail, name="product_detail"),
    path("products/<int:pk>/review/", views.add_review,   name="add_review"),
    path("create/category/",        views.create_category, name="create_category"),
    path("create/product/",         views.create_product,  name="create_product"),
]
