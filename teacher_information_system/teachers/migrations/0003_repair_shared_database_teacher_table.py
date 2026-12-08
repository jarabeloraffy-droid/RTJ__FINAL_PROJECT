from django.db import migrations


def ensure_teacher_table_exists(apps, schema_editor):
    Teacher = apps.get_model('teachers', 'Teacher')
    table_name = Teacher._meta.db_table
    existing_tables = schema_editor.connection.introspection.table_names()

    if table_name not in existing_tables:
        schema_editor.create_model(Teacher)


class Migration(migrations.Migration):
    dependencies = [
        ('teachers', '0002_alter_teacher_first_name_alter_teacher_last_name'),
    ]

    operations = [
        migrations.RunPython(ensure_teacher_table_exists, migrations.RunPython.noop),
    ]
