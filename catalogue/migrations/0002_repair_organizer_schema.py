from django.db import migrations


def repair_organizer_schema(apps, schema_editor):
    connection = schema_editor.connection
    tables = set(connection.introspection.table_names())
    organizer_model = apps.get_model("catalogue", "Organizer")
    event_model = apps.get_model("catalogue", "Event")

    if organizer_model._meta.db_table not in tables:
        schema_editor.create_model(organizer_model)

    with connection.cursor() as cursor:
        event_columns = {
            column.name
            for column in connection.introspection.get_table_description(
                cursor, event_model._meta.db_table
            )
        }
    organizer_field = event_model._meta.get_field("organizer")
    if organizer_field.column not in event_columns:
        schema_editor.add_field(event_model, organizer_field)


class Migration(migrations.Migration):

    dependencies = [
        ("catalogue", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(repair_organizer_schema, migrations.RunPython.noop),
    ]
