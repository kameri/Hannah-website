from django.db import migrations, models
import django.db.models.deletion


def create_slugs(apps, schema_editor):
    Project = apps.get_model("core", "Project")
    from django.utils.text import slugify

    used = set()
    for project in Project.objects.all().order_by("id"):
        base = slugify(project.title) or f"project-{project.pk}"
        slug = base
        counter = 2
        while slug in used or Project.objects.filter(slug=slug).exclude(pk=project.pk).exists():
            slug = f"{base}-{counter}"
            counter += 1
        project.slug = slug
        project.save(update_fields=["slug"])
        used.add(slug)


class Migration(migrations.Migration):
    dependencies = [
        ("core", "0001_initial"),
    ]

    operations = [
        migrations.AddField(
            model_name="project",
            name="slug",
            field=models.SlugField(blank=True, max_length=220),
        ),
        migrations.AddField(
            model_name="project",
            name="short_description",
            field=models.CharField(blank=True, max_length=300),
        ),
        migrations.AddField(
            model_name="project",
            name="focus_area",
            field=models.CharField(blank=True, max_length=200),
        ),
        migrations.AddField(
            model_name="project",
            name="beneficiaries",
            field=models.CharField(blank=True, max_length=200),
        ),
        migrations.AddField(
            model_name="project",
            name="partners",
            field=models.TextField(blank=True),
        ),
        migrations.AddField(
            model_name="project",
            name="status",
            field=models.CharField(
                choices=[
                    ("planned", "Planned"),
                    ("ongoing", "Ongoing"),
                    ("completed", "Completed"),
                    ("archived", "Archived"),
                ],
                default="completed",
                max_length=20,
            ),
        ),
        migrations.AddField(
            model_name="project",
            name="main_image",
            field=models.ImageField(blank=True, null=True, upload_to="projects/"),
        ),
        migrations.AddField(
            model_name="project",
            name="updated_at",
            field=models.DateTimeField(auto_now=True),
        ),
        migrations.RunPython(create_slugs, migrations.RunPython.noop),
        migrations.AlterField(
            model_name="project",
            name="slug",
            field=models.SlugField(blank=True, max_length=220, unique=True),
        ),
        migrations.AlterField(
            model_name="project",
            name="status",
            field=models.CharField(
                choices=[
                    ("planned", "Planned"),
                    ("ongoing", "Ongoing"),
                    ("completed", "Completed"),
                    ("archived", "Archived"),
                ],
                default="planned",
                max_length=20,
            ),
        ),
        migrations.AddField(
            model_name="teammember",
            name="location",
            field=models.CharField(blank=True, default="Kamukunji, Kenya", max_length=200),
        ),
        migrations.AddField(
            model_name="teammember",
            name="photo",
            field=models.ImageField(blank=True, null=True, upload_to="team/"),
        ),
        migrations.AddField(
            model_name="teammember",
            name="facebook_url",
            field=models.URLField(blank=True),
        ),
        migrations.AddField(
            model_name="teammember",
            name="instagram_url",
            field=models.URLField(blank=True),
        ),
        migrations.AddField(
            model_name="teammember",
            name="linkedin_url",
            field=models.URLField(blank=True),
        ),
        migrations.AddField(
            model_name="teammember",
            name="display_order",
            field=models.PositiveIntegerField(default=0),
        ),
        migrations.AlterField(
            model_name="teammember",
            name="bio",
            field=models.TextField(blank=True),
        ),
        migrations.CreateModel(
            name="ProjectDocument",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=200)),
                ("file", models.FileField(upload_to="projects/documents/")),
                ("display_order", models.PositiveIntegerField(default=0)),
                ("project", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="documents", to="core.project")),
            ],
            options={"ordering": ["display_order", "id"]},
        ),
        migrations.CreateModel(
            name="ProjectGalleryImage",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("image", models.ImageField(upload_to="projects/gallery/")),
                ("caption", models.CharField(blank=True, max_length=200)),
                ("display_order", models.PositiveIntegerField(default=0)),
                ("project", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="gallery", to="core.project")),
            ],
            options={"ordering": ["display_order", "id"]},
        ),
        migrations.CreateModel(
            name="ProjectImpact",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("icon", models.CharField(default="fas fa-chart-line", help_text="Font Awesome class, e.g. fas fa-users", max_length=80)),
                ("value", models.CharField(max_length=100)),
                ("label", models.CharField(max_length=200)),
                ("display_order", models.PositiveIntegerField(default=0)),
                ("project", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="impacts", to="core.project")),
            ],
            options={"ordering": ["display_order", "id"]},
        ),
    ]
