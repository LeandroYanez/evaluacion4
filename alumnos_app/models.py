from decimal import Decimal

from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Alumno(models.Model):
    rut = models.CharField(max_length=12, unique=True)
    nombres = models.CharField(max_length=100)
    apellidos = models.CharField(max_length=100)
    email = models.EmailField(max_length=254)
    carrera = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.rut} - {self.nombres} {self.apellidos}"


class AsignaturaSemestre(models.Model):
    codigo = models.CharField(max_length=20)
    nombre = models.CharField(max_length=100)
    semestre = models.CharField(max_length=20)
    nota_final = models.DecimalField(
        max_digits=3,
        decimal_places=1,
        validators=[MinValueValidator(Decimal("4.0")), MaxValueValidator(Decimal("7.0"))],
    )
    alumno = models.ForeignKey(
        Alumno,
        on_delete=models.CASCADE,
        related_name="asignaturas",
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["alumno", "codigo"],
                name="unico_codigo_por_alumno",
            ),
        ]

    def __str__(self):
        return f"{self.codigo} - {self.nombre}"
