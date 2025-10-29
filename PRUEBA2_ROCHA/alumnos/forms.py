from django import forms
from .models import Alumno
import re


class AlumnoForm(forms.ModelForm):
    rut = forms.CharField(
        max_length=12,
        required=True,
        label="RUT",
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Ej: 12.345.678-9'
        }),
        error_messages={'required': 'Rellene los espacios en blanco'}
    )

    class Meta:
        model = Alumno
        # SOLO RUT (no hay alumno_id)
        fields = ['rut', 'nombre', 'nota1', 'nota2', 'nota3', 'carrera']

        error_messages = {
            'nombre': {'required': 'Rellene los espacios en blanco'},
            'nota1': {'required': 'Rellene los espacios en blanco'},
            'nota2': {'required': 'Rellene los espacios en blanco'},
            'nota3': {'required': 'Rellene los espacios en blanco'},
            'carrera': {'required': 'Seleccione una carrera'},
        }

        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ingrese nombre completo'}),
            'nota1': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1', 'min': '1.0', 'max': '7.0'}),
            'nota2': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1', 'min': '1.0', 'max': '7.0'}),
            'nota3': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1', 'min': '1.0', 'max': '7.0'}),
            'carrera': forms.Select(attrs={'class': 'form-select'}),
        }

    # ---------- RUT: formato + dígito verificador + normalización ----------
    def clean_rut(self):
        rut_in = self.cleaned_data.get('rut', '')
        # limpiar y dejar 12345678K
        rut = rut_in.replace('.', '').replace('-', '').upper().strip()

        if not re.match(r'^\d{7,8}[0-9K]$', rut):
            raise forms.ValidationError('Ingrese un RUT válido, ejemplo: 12.345.678-9 o 12.345.678-K')

        cuerpo, dv = rut[:-1], rut[-1]

        # algoritmo SII
        suma = 0
        multiplo = 2
        for d in reversed(cuerpo):
            suma += int(d) * multiplo
            multiplo = 2 if multiplo == 7 else multiplo + 1
        resto = 11 - (suma % 11)
        dv_esperado = 'K' if resto == 10 else '0' if resto == 11 else str(resto)

        if dv != dv_esperado:
            raise forms.ValidationError('El dígito verificador del RUT no es válido.')

        # normalizado para BD: 12345678-9 (sin puntos, con guion)
        return f'{cuerpo}-{dv}'

    # ---------- Validaciones campo a campo ----------
    def clean_nombre(self):
        nombre = self.cleaned_data.get('nombre', '').strip()
        if not nombre:
            raise forms.ValidationError('Rellene los espacios en blanco')
        if not re.match(r'^[A-Za-zÁÉÍÓÚáéíóúÑñ\s]+$', nombre):
            raise forms.ValidationError('El nombre solo puede contener letras y espacios.')
        return nombre

    # ---------- Validación cruzada ----------
    def clean(self):
        cleaned = super().clean()

        # Notas: validar rango solo si hay valor (para no duplicar "required")
        for campo in ('nota1', 'nota2', 'nota3'):
            valor = cleaned.get(campo)
            if valor is not None and valor != '':
                if not (1.0 <= valor <= 7.0):
                    self.add_error(campo, 'La nota debe estar entre 1.0 y 7.0.')

        # RUT duplicado con mensaje claro
        rut = cleaned.get('rut')
        if rut:
            qs = Alumno.objects.filter(rut=rut)
            if self.instance.pk:
                qs = qs.exclude(pk=self.instance.pk)
            if qs.exists():
                self.add_error('rut', 'Ya existe un alumno con este RUT.')

        return cleaned
