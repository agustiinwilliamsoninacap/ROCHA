from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Alumno(models.Model):
    CARRERAS = [
        ('INFORMATICA', 'Informática'),
        ('ADMINISTRACION', 'Administración'),
        ('MECANICA', 'Mecánica'),
        ('CONSTRUCCION', 'Construcción'),
        ('ROBOTICA', 'Robótica'),
        ('CONTABILIDAD', 'Contabilidad'),
    ]

    # RUT único (dejamos null/blank True solo para primera migración si ya hay datos)
    rut = models.CharField('RUT', max_length=12, unique=True)

    nombre = models.CharField('Nombre', max_length=120)

    nota1 = models.FloatField('Nota 1', validators=[MinValueValidator(1.0), MaxValueValidator(7.0)])
    nota2 = models.FloatField('Nota 2', validators=[MinValueValidator(1.0), MaxValueValidator(7.0)])
    nota3 = models.FloatField('Nota 3', validators=[MinValueValidator(1.0), MaxValueValidator(7.0)])

    fecha_ingreso = models.DateField('Fecha de ingreso', auto_now_add=True)
    carrera = models.CharField('Carrera', max_length=20, choices=CARRERAS)

    class Meta:
        ordering = ['nombre']
        verbose_name = 'Alumno'
        verbose_name_plural = 'Alumnos'

    def __str__(self):
        return f"{self.rut} - {self.nombre}"

    @property
    def promedio(self):
        return round((self.nota1 + self.nota2 + self.nota3) / 3, 1)

    @property
    def aprobado(self):
        return self.promedio >= 4.0

    @property
    def rut_formateado(self):
        """Devuelve 12.345.678-9 a partir de 12345678-9."""
        if not self.rut or '-' not in self.rut:
            return self.rut
        cuerpo, dv = self.rut.split('-')
        cuerpo = ''.join(filter(str.isdigit, cuerpo))
        partes = []
        while cuerpo:
            partes.insert(0, cuerpo[-3:])
            cuerpo = cuerpo[:-3]
        return f"{'.'.join(partes)}-{dv}"
