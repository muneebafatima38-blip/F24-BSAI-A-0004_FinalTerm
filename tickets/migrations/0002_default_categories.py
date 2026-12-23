from django.db import migrations


def add_default_categories(apps, schema_editor):
    Category = apps.get_model("tickets", "Category")
    for name in ("Network", "Hardware"):
        Category.objects.get_or_create(name=name)


def remove_default_categories(apps, schema_editor):
    Category = apps.get_model("tickets", "Category")
    Category.objects.filter(name__in=("Network", "Hardware"), tickets__isnull=True).delete()


class Migration(migrations.Migration):
    dependencies = [("tickets", "0001_initial")]
    operations = [migrations.RunPython(add_default_categories, remove_default_categories)]
