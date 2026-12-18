from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

# Create your models here.

class ClientePotencial(models.Model):
    RUT = models.CharField(max_length=12, unique=True)
    nombre_completo = models.CharField(max_length=100)
    direccion = models.CharField(max_length=255)
    telefono = models.CharField(max_length=15)
    correo_electronico = models.EmailField()

    def __str__(self):
        return self.nombre_completo

class Caso(models.Model):
    cliente = models.ForeignKey(ClientePotencial, on_delete=models.CASCADE)
    descripcion = models.TextField()
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    respondido = models.BooleanField(default=False)

    def __str__(self):
        return f'Caso {self.id} - {self.cliente.nombre_completo}'


class UserProfile(models.Model):
    USER_TYPE_CHOICES = (
        ('worker', 'Worker'),
        ('customer', 'Customer'),
    )
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    user_type = models.CharField(max_length=10, choices=USER_TYPE_CHOICES)

@receiver(post_save, sender=User)
def create_or_update_user_profile(sender, instance, created, **kwargs):
    """Ensure every User has an associated UserProfile."""
    if created:
        UserProfile.objects.get_or_create(user=instance)
    elif hasattr(instance, 'userprofile'):
        instance.userprofile.save()
