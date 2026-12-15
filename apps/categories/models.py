# from django.db import models
# from django.utils.text import slugify


# class Category(models.Model):
#     name = models.CharField(max_length=150)
    
#     slug = models.SlugField(
#         max_length=180,
#         unique=True,
#         blank=True
#     )

#     description = models.TextField(
#         blank=True,
#         null=True
#     )

#     icon = models.ImageField(
#             upload_to="icons/",
#             blank=True,
#             null=True
#     )

#     # Naya location field add kiya hai
#     location = models.CharField(
#         max_length=100,
#         blank=True,
#         null=True,
#         db_index=True
#     )

#     parent = models.ForeignKey(
#         "self",
#         on_delete=models.PROTECT,
#         related_name="subcategories",
#         blank=True,
#         null=True
#     )

#     is_active = models.BooleanField(default=True)
#     sort_order = models.PositiveIntegerField(default=0)
#     created_at = models.DateTimeField(auto_now_add=True)
#     updated_at = models.DateTimeField(auto_now=True)

#     class Meta:
#         db_table = "categories"
#         ordering = ["sort_order", "name"]
#         verbose_name = "Category"
#         verbose_name_plural = "Categories"

#     def save(self, *args, **kwargs):
#         if not self.slug:
#             base_slug = slugify(self.name)
#             slug = base_slug
#             counter = 1

#             while Category.objects.filter(slug=slug).exclude(pk=self.pk).exists():
#                 slug = f"{base_slug}-{counter}"
#                 counter += 1

#             self.slug = slug

#         super().save(*args, **kwargs)

#     def __str__(self):
#         return f"{self.name} ({self.location})" if self.location else self.name


from django.db import models
from django.utils.text import slugify


class Category(models.Model):
    name = models.CharField(max_length=150)

    slug = models.SlugField(
        max_length=180,
        unique=True,
        blank=True
    )

    description = models.TextField(
        blank=True,
        null=True
    )

    icon = models.ImageField(
        upload_to="icons/",
        blank=True,
        null=True
    )

    parent = models.ForeignKey(
        "self",
        on_delete=models.PROTECT,
        related_name="subcategories",
        blank=True,
        null=True
    )

    is_active = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "categories"
        ordering = ["sort_order", "name"]
        verbose_name = "Category"
        verbose_name_plural = "Categories"

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name)
            slug = base_slug
            counter = 1

            while Category.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1

            self.slug = slug

        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class CityCategory(models.Model):
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="city_mappings"
    )

    city = models.CharField(
        max_length=100,
        db_index=True
    )

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "city_categories"
        ordering = ["city", "category__sort_order"]

        constraints = [
            models.UniqueConstraint(
                fields=["category", "city"],
                name="unique_category_city"
            )
        ]

    def save(self, *args, **kwargs):
        self.city = self.city.strip().title()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.category.name} - {self.city}"