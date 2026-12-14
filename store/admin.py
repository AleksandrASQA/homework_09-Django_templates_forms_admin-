from django.contrib import admin
from .models import Category, Product, Tag

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')
    search_fields = ('name',)

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')
    filter_horizontal = ('products',)

@admin.action(description="Опубликовать выбранные товары")
def make_published(modeladmin, request, queryset):
    updated = queryset.update(is_published=True)
    modeladmin.message_user(request, f"Опубликовано товаров: {updated}")

@admin.action(description="Снять с публикации")
def make_unpublished(modeladmin, request, queryset):
    updated = queryset.update(is_published=False)
    modeladmin.message_user(request, f"Снято с публикации: {updated}")

@admin.action(description="Увеличить цену на 10%%")
def increase_price(modeladmin, request, queryset):
    from django.db.models import F
    from decimal import Decimal
    updated = queryset.update(price=F('price') * Decimal('1.10'))
    modeladmin.message_user(request, f"Цена увеличена у {updated} товаров")

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'is_published', 'created_at')
    list_filter = ('is_published', 'category')
    search_fields = ('name', 'description')
    list_editable = ('is_published', 'price')
    actions = [make_published, make_unpublished, increase_price] 