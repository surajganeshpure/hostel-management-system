from django.contrib import admin
from hostel import views
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # path('admin/', admin.site.urls),
    path('', include('hostel.urls')),
    path(
        'logout/',
        views.custom_logout,
        name='custom_logout'
),
]