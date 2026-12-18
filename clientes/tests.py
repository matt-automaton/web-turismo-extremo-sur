from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Caso, ClientePotencial, UserProfile


class ModelsTestCase(TestCase):
    def test_cliente_potencial_str(self):
        cliente = ClientePotencial.objects.create(
            RUT='12345678-9',
            nombre_completo='Ana Pérez',
            direccion='Av. Costanera 123',
            telefono='+56912345678',
            correo_electronico='ana@example.com',
        )
        self.assertEqual(str(cliente), 'Ana Pérez')

    def test_caso_defaults_and_str(self):
        cliente = ClientePotencial.objects.create(
            RUT='98765432-1',
            nombre_completo='Luis Soto',
            direccion='Calle Sur 45',
            telefono='+56987654321',
            correo_electronico='luis@example.com',
        )
        caso = Caso.objects.create(
            cliente=cliente,
            descripcion='Consulta sobre tour a Torres del Paine',
        )
        self.assertFalse(caso.respondido)
        self.assertEqual(str(caso), f'Caso {caso.id} - Luis Soto')

    def test_user_profile_created_via_signal(self):
        user = User.objects.create_user(username='testuser', password='StrongPassword123!')
        self.assertTrue(UserProfile.objects.filter(user=user).exists())


class PublicViewsTestCase(TestCase):
    def test_root_redirects_to_homepage(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, '/clientes/index/')

    def test_public_pages_render_ok(self):
        for url_name in ('homepage', 'sobre_nosotros', 'donde_estamos', 'login', 'register'):
            response = self.client.get(reverse(url_name))
            self.assertEqual(response.status_code, 200, f'Failed on {url_name}')


class AuthAndPermissionsTestCase(TestCase):
    def setUp(self):
        self.worker = User.objects.create_user(username='worker1', password='StrongPassword123!')
        self.worker.userprofile.user_type = 'worker'
        self.worker.userprofile.save()

        self.customer = User.objects.create_user(username='customer1', password='StrongPassword123!')
        self.customer.userprofile.user_type = 'customer'
        self.customer.userprofile.save()

    def test_protected_routes_require_login(self):
        for url_name in ('home', 'listar_clientes', 'listar_casos', 'worker_dashboard', 'customer_dashboard'):
            response = self.client.get(reverse(url_name))
            self.assertEqual(response.status_code, 302, f'{url_name} should redirect anonymous users')
            self.assertIn('/clientes/login/', response.url)

    def test_worker_login_redirects_to_worker_dashboard(self):
        response = self.client.post(
            reverse('login'),
            {'username': 'worker1', 'password': 'StrongPassword123!'},
        )
        self.assertRedirects(response, reverse('worker_dashboard'))

    def test_customer_login_redirects_to_customer_dashboard(self):
        response = self.client.post(
            reverse('login'),
            {'username': 'customer1', 'password': 'StrongPassword123!'},
        )
        self.assertRedirects(response, reverse('customer_dashboard'))

    def test_register_creates_user_and_profile(self):
        response = self.client.post(
            reverse('register'),
            {
                'username': 'new_worker',
                'password1': 'ComplexPass2024!',
                'password2': 'ComplexPass2024!',
                'user_type': 'worker',
            },
        )
        self.assertRedirects(response, reverse('login'))
        new_user = User.objects.get(username='new_worker')
        self.assertEqual(new_user.userprofile.user_type, 'worker')


class CrudViewsTestCase(TestCase):
    def setUp(self):
        self.worker = User.objects.create_user(username='worker_crud', password='StrongPassword123!')
        self.worker.userprofile.user_type = 'worker'
        self.worker.userprofile.save()
        self.cliente = ClientePotencial.objects.create(
            RUT='11222333-4',
            nombre_completo='Camila Rojas',
            direccion='Los Robles 500',
            telefono='+56911223344',
            correo_electronico='camila@example.com',
        )

    def test_registrar_cliente(self):
        response = self.client.post(
            reverse('registrar_cliente'),
            {
                'RUT': '22333444-5',
                'nombre_completo': 'Pedro Díaz',
                'direccion': 'Prat 890',
                'telefono': '+56922334455',
                'correo_electronico': 'pedro@example.com',
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertTrue(ClientePotencial.objects.filter(RUT='22333444-5').exists())

    def test_editar_cliente_authenticated(self):
        self.client.force_login(self.worker)
        response = self.client.post(
            reverse('editar_cliente', args=[self.cliente.id]),
            {
                'RUT': '11222333-4',
                'nombre_completo': 'Camila Rojas Actualizada',
                'direccion': 'Los Robles 501',
                'telefono': '+56911223344',
                'correo_electronico': 'camila@example.com',
            },
        )
        self.assertEqual(response.status_code, 200)
        self.cliente.refresh_from_db()
        self.assertEqual(self.cliente.nombre_completo, 'Camila Rojas Actualizada')

    def test_borrar_cliente_authenticated(self):
        self.client.force_login(self.worker)
        response = self.client.get(reverse('borrar_cliente', args=[self.cliente.id]))
        self.assertEqual(response.status_code, 200)
        self.assertFalse(ClientePotencial.objects.filter(id=self.cliente.id).exists())

    def test_borrar_cliente_not_found_returns_404(self):
        self.client.force_login(self.worker)
        response = self.client.get(reverse('borrar_cliente', args=[99999]))
        self.assertEqual(response.status_code, 404)

    def test_registrar_y_listar_casos(self):
        response = self.client.post(
            reverse('registrar_caso'),
            {
                'cliente': self.cliente.id,
                'descripcion': 'Cotización excursión glaciar',
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Caso.objects.count(), 1)

        self.client.force_login(self.worker)
        list_response = self.client.get(reverse('listar_casos'))
        self.assertEqual(list_response.status_code, 200)
        self.assertContains(list_response, 'Cotización excursión glaciar')
