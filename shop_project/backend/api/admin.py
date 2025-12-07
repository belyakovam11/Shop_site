from django.contrib import admin
from django.utils.html import format_html
from .models import User, Category, Product, Order, OrderItem, Favorite


# ==============================================================
#  Превью изображения товара
# ==============================================================
@admin.display(description="Превью")
def product_image_preview(obj):
    if obj.image:
        return format_html(
            '<img src="{}" style="width:70px; height:auto; border-radius:5px;">',
            obj.image.url,
        )
    return "—"


# ==============================================================
#  Цветные категории
# ==============================================================
@admin.display(description="Категория")
def colored_category(obj):
    colors = ["#5DADE2", "#58D68D", "#F5B041", "#EC7063", "#AF7AC5"]
    color = colors[obj.id % len(colors)]
    return format_html(
        '<span style="padding:3px 7px; border-radius:4px; background:{}; color:white;">{}</span>',
        color,
        obj.name,
    )


# ==============================================================
#  Inline — элементы заказа
# ==============================================================
class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1
    autocomplete_fields = ("product",)
    readonly_fields = ("product",)


# ==============================================================
#   Product Admin
# ==============================================================
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "price", colored_category, product_image_preview, "created_at")
    list_filter = ("category",)
    search_fields = ("name", "description")
    autocomplete_fields = ("category",)
    readonly_fields = ("created_at", product_image_preview)

    ordering = ("-created_at",)

    fieldsets = (
        ("Основное", {
            "fields": ("name", "description", "category", "price")
        }),
        ("Изображение", {
            "fields": ("image", product_image_preview),
        }),
        ("Дополнительно", {
            "fields": ("created_at",),
        }),
    )


# ==============================================================
#   Category Admin
# ==============================================================
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "description")
    search_fields = ("name",)
    ordering = ("name",)


# ==============================================================
#   Order Admin
# ==============================================================
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "status", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("user__username", "id")
    ordering = ("-created_at",)

    inlines = [OrderItemInline]


# ==============================================================
#   User Admin
# ==============================================================
@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ("username", "email", "rating", "is_staff")
    search_fields = ("username", "email")
    ordering = ("username",)


# ==============================================================
#   Favorite Admin
# ==============================================================
@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ("user", "product")
    search_fields = ("user__username", "product__name")
