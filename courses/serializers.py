from rest_framework import serializers

from .models import FAQ, Audience, Course, Module, Outcome, Plan, Skill


class PlanSerializer(serializers.ModelSerializer):
    slug = serializers.ReadOnlyField()
    savings = serializers.ReadOnlyField()
    features = serializers.ReadOnlyField(source="feature_list")

    class Meta:
        model = Plan
        fields = ["name", "slug", "description", "price", "savings", "features"]


class ModuleSerializer(serializers.ModelSerializer):
    topics = serializers.ReadOnlyField(source="topic_list")

    class Meta:
        model = Module
        fields = ["title", "weeks", "topics", "project"]


class FAQSerializer(serializers.ModelSerializer):
    class Meta:
        model = FAQ
        fields = ["question", "answer"]


class SkillSerializer(serializers.ModelSerializer):
    class Meta:
        model = Skill
        fields = ["title", "detail"]


class AudienceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Audience
        fields = ["title", "text"]


class OutcomeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Outcome
        fields = ["title", "salary", "text"]


class CourseListSerializer(serializers.ModelSerializer):
    """What the course cards need."""
    program_name = serializers.CharField(source="get_program_display", read_only=True)
    level = serializers.CharField(source="get_level_display", read_only=True)
    mode = serializers.CharField(source="get_mode_display", read_only=True)
    discounted_price = serializers.ReadOnlyField()
    savings = serializers.ReadOnlyField()
    has_discount = serializers.ReadOnlyField()
    plans = PlanSerializer(many=True, read_only=True)

    class Meta:
        model = Course
        fields = [
            "title", "slug", "kicker", "description", "image",
            "program", "program_name", "duration", "module_count", "level", "mode",
            "batch_size", "start_date", "price", "discount_percent",
            "discounted_price", "savings", "has_discount", "badge",
            "scholarship_note", "featured", "plans",
        ]


class CourseDetailSerializer(CourseListSerializer):
    """Everything the course page needs."""
    curriculum = ModuleSerializer(many=True, read_only=True)
    faqs = FAQSerializer(many=True, read_only=True)
    skills = SkillSerializer(many=True, read_only=True)
    audiences = AudienceSerializer(many=True, read_only=True)
    outcomes = OutcomeSerializer(many=True, read_only=True)

    class Meta(CourseListSerializer.Meta):
        fields = CourseListSerializer.Meta.fields + [
            "tagline", "long_description", "schedule", "prerequisites",
            "credential", "curriculum", "skills", "audiences", "outcomes", "faqs",
        ]