
from django.db import migrations,models
import django.db.models.deletion
from django.conf import settings

class Migration(migrations.Migration):

    initial=True

    dependencies=[
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations=[
        migrations.CreateModel(
            name='Task',
            fields=[
                ('id',models.BigAutoField(primary_key=True,serialize=False)),
                ('title',models.CharField(max_length=200)),
                ('description',models.TextField()),
                ('completed',models.BooleanField(default=False)),
                ('user',models.ForeignKey(on_delete=django.db.models.deletion.CASCADE,to=settings.AUTH_USER_MODEL)),
            ],
        ),
    ]
