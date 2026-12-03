from django.contrib import admin


from django.contrib import admin
from .models import Category, Artwork, ArtworkImage


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'is_active', 'created_at')
    list_filter = ('is_active',)
    search_fields = ('name',)
    prepopulated_fields = {'slug': ('name',)}
    ordering = ('name',)


class ArtworkImageInline(admin.TabularInline):
    model = ArtworkImage
    extra = 1


@admin.register(Artwork)
class ArtworkAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'category',
        'price',
        'status',
        'is_featured',
        'created_at',
    )

    list_filter = ('status', 'category', 'is_featured')
    search_fields = ('title', 'description')
    prepopulated_fields = {'slug': ('title',)}
    inlines = [ArtworkImageInline]
    list_editable = ('status', 'is_featured')
    ordering = ('-created_at',)
