from rest_framework import serializers
from rest_framework.validators import UniqueTogetherValidator

from .models import Alumno, AsignaturaSemestre


class AlumnoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Alumno
        fields = "__all__"


class AsignaturaSemestreSerializer(serializers.ModelSerializer):
    class Meta:
        model = AsignaturaSemestre
        fields = "__all__"
        validators = [
            UniqueTogetherValidator(
                queryset=AsignaturaSemestre.objects.all(),
                fields=["alumno", "codigo"],
                message="El alumno ya tiene registrada una asignatura con ese código.",
            ),
        ]
