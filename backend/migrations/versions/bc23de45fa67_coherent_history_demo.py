"""replace random history demo text with coherent veterinary examples

Revision ID: bc23de45fa67
Revises: ab12cd34ef56
"""

from alembic import op


revision = "bc23de45fa67"
down_revision = "ab12cd34ef56"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute("""
        UPDATE historias_clinicas h
        SET diagnostico = CASE lower(m.especie)
            WHEN 'perro' THEN 'Gastroenteritis leve con signos de deshidratación'
            WHEN 'gato' THEN 'Dermatitis parasitaria superficial'
            WHEN 'conejo' THEN 'Sobrecrecimiento dental con irritación oral leve'
            WHEN 'ave' THEN 'Irritación respiratoria leve'
            ELSE 'Evaluación clínica general sin signos de gravedad'
        END,
        tratamiento = CASE lower(m.especie)
            WHEN 'perro' THEN 'Dieta blanda, hidratación y control veterinario en 48 horas'
            WHEN 'gato' THEN 'Antiparasitario según peso, limpieza del entorno y revisión en 7 días'
            WHEN 'conejo' THEN 'Ajuste de alimentación con heno, revisión odontológica y control en 7 días'
            WHEN 'ave' THEN 'Reposo, ambiente ventilado sin corrientes y control veterinario en 48 horas'
            ELSE 'Observación, cuidados generales y control veterinario programado'
        END,
        observaciones = CASE lower(m.especie)
            WHEN 'perro' THEN 'Se recomienda vigilar apetito, consumo de agua y frecuencia de deposiciones.'
            WHEN 'gato' THEN 'Se recomienda revisar piel y pelaje, y mantener actualizado el control antiparasitario.'
            WHEN 'conejo' THEN 'Se recomienda vigilar consumo de heno, apetito y desgaste de incisivos.'
            WHEN 'ave' THEN 'Se recomienda vigilar respiración, actividad y consumo de alimento.'
            ELSE 'Continuar observación de signos clínicos y acudir a control si empeoran.'
        END
        FROM mascotas m
        WHERE h.mascota_id = m.id
    """)


def downgrade() -> None:
    op.execute("""
        UPDATE historias_clinicas
        SET diagnostico = 'Evaluación clínica general',
            tratamiento = 'Seguimiento veterinario',
            observaciones = NULL
    """)
