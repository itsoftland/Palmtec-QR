from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('TicketAppB', '0038_username_unique_per_company'),
    ]

    operations = [
        migrations.AlterField(
            model_name='etmdevice',
            name='scert_code',
            field=models.CharField(max_length=10, null=True),
        ),
    ]
