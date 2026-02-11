from django.contrib import admin
from django.urls import path
from .views import login_view, admin_dashboard, owner_dashboard, tenant_dashboard,logout_view,create_owner   

urlpatterns = [
    # path('admin/', admin.site.urls),
    path('', login_view, name='login'),
    path('admin-dashboard/', admin_dashboard, name='admin_dashboard'),
    path('owner-dashboard/', owner_dashboard, name='owner_dashboard'),
    path('tenant-dashboard/', tenant_dashboard, name='tenant_dashboard'),
    path('logout/', logout_view, name='logout'),
    path('create-owner/', create_owner, name='create_owner'),
]
