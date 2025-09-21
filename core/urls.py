from django.urls import path
from .views import (
    login_view,
    dashboard_view,
    account_detail_view,
    product_detail_view,
    product_list_view,
    add_card_view,
    test_view,
    logout_view,  # ✅ Added import
)

urlpatterns = [
    path('', login_view, name='login'),  # Root URL: login page
    path('dashboard/', dashboard_view, name='dashboard'),
    path('account/<int:account_id>/', account_detail_view, name='account_detail'),
    path('product/<int:product_id>/', product_detail_view, name='product_detail'),
    path('products/', product_list_view, name='product_list'),  
    path('add-card/', add_card_view, name='add_card'),
    path('logout/', logout_view, name='logout'),  # ✅ Added logout route
    path('test/', test_view, name='test'),
]
