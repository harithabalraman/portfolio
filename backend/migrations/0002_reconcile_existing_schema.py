from django.db import migrations


def reconcile_existing_schema(apps, schema_editor):
    connection = schema_editor.connection
    cursor = connection.cursor()
    existing_tables = set(connection.introspection.table_names(cursor))

    for model_name in (
        "PortfolioProfile",
        "SkillCategory",
        "Project",
        "Experience",
        "Education",
        "Certification",
    ):
        model = apps.get_model("backend", model_name)
        table = model._meta.db_table
        if table not in existing_tables:
            continue

        columns = {
            column.name
            for column in connection.introspection.get_table_description(cursor, table)
        }
        for field in model._meta.local_fields:
            if field.column not in columns:
                schema_editor.add_field(model, field)
                columns.add(field.column)

    profile = apps.get_model("backend", "PortfolioProfile")
    profile_table = profile._meta.db_table
    profile_columns = {
        column.name
        for column in connection.introspection.get_table_description(
            cursor, profile_table
        )
    }
    if "title" in profile_columns:
        quote = connection.ops.quote_name
        role_field = profile._meta.get_field("role")
        cursor.execute(
            f"UPDATE {quote(profile_table)} "
            f"SET {quote(role_field.column)} = {quote('title')} "
            f"WHERE {quote('title')} IS NOT NULL "
            f"AND {quote('title')} != '' "
            f"AND {quote(role_field.column)} = %s",
            [role_field.get_default()],
        )


class Migration(migrations.Migration):
    dependencies = [("backend", "0001_initial")]

    operations = [
        migrations.RunPython(
            reconcile_existing_schema,
            reverse_code=migrations.RunPython.noop,
        ),
    ]
