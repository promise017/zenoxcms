from django.db import models


class TeamMember(models.Model):
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=150, help_text='e.g. "Senior Mentor — AI & Machine Learning"')
    bio = models.TextField(blank=True, help_text="Short paragraph about them")
    photo = models.ImageField(upload_to="team/", blank=True)
    order = models.PositiveSmallIntegerField(default=0, help_text="Lower numbers show first")
    published = models.BooleanField(default=True, help_text="Untick to hide from the website")

    class Meta:
        ordering = ["order", "name"]

    def __str__(self):
        return self.name