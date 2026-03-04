from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from .views import *

urlpatterns = [
    path('', index, name='index_page'),
    path('vehicle/<int:pk>/', vehicle_detail, name='vehicle_detail'),
    path('calculator/', calculator_page, name='calculator_page'),
    path('import-guide/', import_guide, name='import_guide'),
    path('stock/', stock_list, name='stock_list'),
    path('start-import/', start_import_page, name='start_import'),
    path('import-success/<int:pk>/', import_success, name='import_success'),
    path('logout/', logout_view, name='logout'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)