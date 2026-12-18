from django.urls import path

from . import views

urlpatterns = [
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('register/', views.register, name='register'),
    path('home/', views.home, name='home'),
    path('registrar/', views.registrar_cliente, name='registrar_cliente'),
    path('clientes/', views.listar_clientes, name='listar_clientes'),
    path('clientes/<int:cliente_id>/editar/', views.editar_cliente, name='editar_cliente'),
    path('clientes/<int:cliente_id>/borrar/', views.borrar_cliente, name='borrar_cliente'),
    path('casos/registrar/', views.registrar_caso, name='registrar_caso'),
    path('casos/', views.listar_casos, name='listar_casos'),
    path('index/', views.home_logged_off, name='homepage'),
    path('sobre_nosotros/', views.sobre_nosotros, name='sobre_nosotros'),
    path('donde_estamos/', views.donde_estamos, name='donde_estamos'),
    path('worker/', views.worker_dashboard, name='worker_dashboard'),
    path('customer/', views.customer_dashboard, name='customer_dashboard'),
]
