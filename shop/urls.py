from django.urls import path
from . import views


urlpatterns=[
    path('',views.home,name='home'),
    path("login/", views.login_view, name="login"),
    path('signup/',views.signup_view,name='signup'),
    path('collections/', views.collections, name='collections'),
    path('collections/<int:cid>/', views.products_by_category, name='products_by_category'),
    path('product/<int:id>/', views.product_details, name='product_details'),



    # path('cart/',views.cart,name='cart'),
    # path("collections/<int:id>/", views.products_by_category, name="products_by_category"),


]