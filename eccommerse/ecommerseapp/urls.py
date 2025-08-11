from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from . import views

urlpatterns = [
    # Home
    path('', views.home, name='home'),

    # Static Pages
    path('about/', views.about, name='about'),
    path('blog/', views.blog, name='blog'),
    path('contact/', views.contact, name='contact'),

    # Auth
    path('login/', views.login_view, name='login'),
    path('signup/', views.signup, name='signup'),
    path('logout/', views.logout_view, name='logout'),

    # Profile
    path('profile/', views.myprofile, name='myprofile'),

    # Products & Cart
    path('products/', views.product_list, name='products'),
    path('cart/', views.cart_view, name='cart'),
    path('checkout/', views.checkout, name='checkout'),


    # Wishlist & Orders
    path('wishlist/', views.wishlist, name='wishlist'),
    path('orders/', views.orders, name='orders'),

    # Cart Actions
    #path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    #path('remove-from-cart/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),

    # Uncomment if you use a separate app for authentication
    # path('auth/', include('authcart.urls')),
]

# ✅ Serve media files in development mode
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
