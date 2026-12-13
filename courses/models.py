from django.core.validators import MaxValueValidator
from django.db import models
from django.utils.text import slugify


def lines(text):
    """Turn a multi-line text box into a list, skipping blank lines."""
    return [line.strip() for line in text.splitlines() if line.strip()]


class Course(models.Model):
    class Program(models.TextChoices):
        WEB = "web-development", "Web Development"
        DATA_AI = "data-ai", "Data & AI"
        CLOUD = "cloud-devops", "Cloud & DevOps"
        MOBILE = "mobile-development", "Mobile Development"
        PM = "project-management", "Project Management"
        FUNDAMENTALS = "computer-fundamentals", "Computer Fundamentals"

    class Level(models.TextChoices):
        BEGINNER = "beginner", "Beginner"
        BEGINNER_INTERMEDIATE = "beginner-intermediate", "Beginner → Intermediate"
        INTERMEDIATE = "intermediate", "Intermediate"
        ADVANCED = "advanced", "Advanced"

    class Mode(models.TextChoices):
        ONLINE = "online", "Online"
        HYBRID = "hybrid", "Hybrid"
        IN_PERSON = "in-person", "In-person"

    # Basics
    title = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, blank=True)
    kicker = models.CharField(max_length=80, blank=True, help_text='Small line above the title, e.g. "Machine learning"')
    tagline = models.CharField(max_length=200, blank=True, help_text="One-line subtitle on the course page eg: From Python and statistics to production machine-learning models.")
    description = models.CharField(max_length=300, help_text="Short text shown on the card")
    long_description = models.TextField(blank=True, help_text="Intro paragraph on the course page")
    image = models.ImageField(upload_to="courses/")
    program = models.CharField(max_length=30, choices=Program.choices)

    # Quick facts
    duration = models.CharField(max_length=50, help_text='e.g. "6 months · 24 weeks"')
    module_count= models.PositiveIntegerField(null=True, blank=True, help_text="Number of modules, e.g. 12")
    schedule = models.CharField(max_length=100, blank=True, help_text='e.g. "3 days/week · 2 hrs/day"')
    level = models.CharField(max_length=30, choices=Level.choices, default=Level.BEGINNER)
    mode = models.CharField(max_length=20, choices=Mode.choices, default=Mode.HYBRID)
    batch_size = models.CharField(max_length=50, blank=True, help_text='e.g. "Max 25 students" or "15–18 seats"')
    start_date = models.DateField(null=True, blank=True)
    prerequisites = models.CharField(max_length=150, blank=True, help_text='e.g. "None · +2 maths helps"')
    credential = models.CharField(max_length=100, blank=True, help_text='e.g. "AI/ML Micro Degree certificate"')

    # Card pricing and labels
    price = models.PositiveIntegerField(help_text="Regular full price in Rs")
    discount_percent = models.PositiveSmallIntegerField(
        default=0,
        validators=[MaxValueValidator(100)],
        help_text="Offer shown on the card. 0 means no discount.",
    )
    badge = models.CharField(max_length=50, blank=True, help_text='e.g. "Most popular", "New"')
    scholarship_note = models.TextField(blank=True, help_text="Leave empty if there is no scholarship")

    # Visibility
    featured = models.BooleanField(default=False, help_text="Show in the homepage Trending section")
    published = models.BooleanField(default=False, help_text="Untick to keep it as a draft")

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    @property
    def has_discount(self):
        return self.discount_percent > 0

    @property
    def discounted_price(self):
        return round(self.price * (100 - self.discount_percent) / 100)

    @property
    def savings(self):
        return self.price - self.discounted_price


class Ordered(models.Model):
    """Base for the repeating rows below. Gives each one an order number."""
    order = models.PositiveSmallIntegerField(default=0, help_text="Lower numbers show first")

    class Meta:
        abstract = True
        ordering = ["order"]


class Plan(Ordered):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="plans")
    name = models.CharField(max_length=50, help_text='e.g. "Early-Bird", "Festive Offer", "Regular"')
    description = models.CharField(max_length=100, blank=True, help_text='e.g. "First 20 enrollees · 50% off"')
    price = models.PositiveIntegerField(help_text="Price in Rs for this plan")
    features = models.TextField(blank=True, help_text="One feature per line")

    def __str__(self):
        return self.name

    @property
    def slug(self):
        return slugify(self.name)

    @property
    def savings(self):
        return max(self.course.price - self.price, 0)

    @property
    def feature_list(self):
        return lines(self.features)


class Module(Ordered):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="curriculum")
    title = models.CharField(max_length=150)
    weeks = models.CharField(max_length=50, blank=True, help_text='e.g. "Weeks 1–2"')
    topics = models.TextField(blank=True, help_text="One topic per line")
    project = models.CharField(max_length=300, blank=True, help_text="The graded project for this module")

    def __str__(self):
        return self.title

    @property
    def topic_list(self):
        return lines(self.topics)


class FAQ(Ordered):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="faqs")
    question = models.CharField(max_length=300)
    answer = models.TextField()

    class Meta(Ordered.Meta):
        verbose_name = "FAQ"
        verbose_name_plural = "FAQs"

    def __str__(self):
        return self.question


class Skill(Ordered):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="skills")
    title = models.CharField(max_length=100, help_text='e.g. "Deep Learning"')
    detail = models.CharField(max_length=150, blank=True, help_text='e.g. "PyTorch · CNNs · transfer learning"')

    def __str__(self):
        return self.title


class Audience(Ordered):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="audiences")
    title = models.CharField(max_length=100, help_text='e.g. "Complete beginners"')
    text = models.TextField()

    def __str__(self):
        return self.title


class Outcome(Ordered):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="outcomes")
    title = models.CharField(max_length=100, help_text='e.g. "Junior ML / Data Science Roles"')
    salary = models.CharField(max_length=100, blank=True, help_text='e.g. "NPR 40K–80K / month"')
    text = models.TextField(blank=True)

    def __str__(self):
        return self.title

    # Certificate section (leave empty to hide the section on the page)

