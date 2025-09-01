from django.urls import path
from . import views


urlpatterns = [
    path('', views.homepageview, name=''),
    path('/bd', views.board_design_view, name='bd'),
    path('/iot', views.iot_view, name='iot'),
    path('/pe', views.product_engineering_view, name='pe'),
    path('/sw', views.software_development_view, name='sw'),

    
]