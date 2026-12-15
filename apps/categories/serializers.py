
# from rest_framework import serializers
# from .models import Category


# class CategorySerializer(serializers.ModelSerializer):

#     icon = serializers.ImageField(
#         required=False,
#         allow_null=True
#     )

#     subcategories = serializers.SerializerMethodField()

#     class Meta:
#         model = Category
#         fields = [
#             "id",
#             "name",
#             "slug",
#             "description",
#             "icon",
#             "location",
#             "parent",
#             "subcategories",
#             "is_active",
#             "sort_order",
#             "created_at",
#             "updated_at",
#         ]

#         read_only_fields = [
#             "id",
#             "slug",
#             "created_at",
#             "updated_at",
#             "subcategories",
#         ]

#     def get_subcategories(self, obj):
#         subcategories = obj.subcategories.filter(is_active=True)

#         return [
#             {
#                 "id": category.id,
#                 "name": category.name,
#                 "slug": category.slug,
#                 "location": category.location,
#             }
#             for category in subcategories
#         ]

#     def validate_parent(self, value):
#         if value and value.parent_id:
#             raise serializers.ValidationError(
#                 "Only two levels of categories are allowed."
#             )
#         return value

#     def validate_name(self, value):
#         queryset = Category.objects.filter(
#             name__iexact=value,
#             parent=self.initial_data.get("parent") or None,
#             location=self.initial_data.get("location") or None
#         )

#         if self.instance:
#             queryset = queryset.exclude(pk=self.instance.pk)

#         if queryset.exists():
#             raise serializers.ValidationError(
#                 "This category already exists for this location."
#             )

#         return value
from rest_framework import serializers
from .models import Category, CityCategory


class CategorySerializer(serializers.ModelSerializer):

    icon = serializers.ImageField(
        required=False,
        allow_null=True
    )

    subcategories = serializers.SerializerMethodField()

    class Meta:
        model = Category
        fields = [
            "id",
            "name",
            "slug",
            "description",
            "icon",
            "parent",
            "subcategories",
            "is_active",
            "sort_order",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "slug",
            "created_at",
            "updated_at",
            "subcategories",
        ]

    def get_subcategories(self, obj):
        subcategories = obj.subcategories.filter(is_active=True)

        return [
            {
                "id": category.id,
                "name": category.name,
                "slug": category.slug,
            }
            for category in subcategories
        ]

    def validate_parent(self, value):
        if value and value.parent_id:
            raise serializers.ValidationError(
                "Only two levels of categories are allowed."
            )
        return value

    def validate_name(self, value):
        parent_id = self.initial_data.get("parent") or None

        queryset = Category.objects.filter(
            name__iexact=value,
            parent_id=parent_id
        )

        if self.instance:
            queryset = queryset.exclude(pk=self.instance.pk)

        if queryset.exists():
            raise serializers.ValidationError(
                "This category already exists."
            )

        return value


class CityCategorySerializer(serializers.ModelSerializer):

    category_name = serializers.CharField(
        source="category.name",
        read_only=True
    )

    category_image = serializers.ImageField(
        source="category.icon",
        read_only=True,
        allow_null=True
    )

    class Meta:
        model = CityCategory
        fields = [
            "id",
            "category",
            "category_name",
            "category_image",
            "city",
            "is_active",
            "created_at",
        ]

        read_only_fields = [
            "id",
            "category_name",
            "category_image",
            "created_at",
        ]

    def validate_city(self, value):
        return value.strip().title()

    def validate(self, attrs):
        category = attrs.get(
            "category",
            getattr(self.instance, "category", None)
        )
        city = attrs.get(
            "city",
            getattr(self.instance, "city", None)
        )

        if category and city:
            queryset = CityCategory.objects.filter(
                category=category,
                city__iexact=city.strip()
            )

            if self.instance:
                queryset = queryset.exclude(pk=self.instance.pk)

            if queryset.exists():
                raise serializers.ValidationError(
                    {"city": "This category is already mapped to this city."}
                )

        return attrs