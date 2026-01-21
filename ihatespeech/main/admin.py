from django.contrib import admin
from django.utils.html import format_html
from .models import ( Track, Event, GalleryImage, 
    ContactMessage, NewsletterSubscriber, MerchItem)
# Register your models here.
@admin.register(Track)
class TrackAdmin(admin.ModelAdmin):
    list_display = [
        'title', 
        'release_date', 
        'is_featured', 
        'plays_count',
        'cover_thumbnail'
    ]
    
    list_filter = ['is_featured', 'release_date']
    
    search_fields = ['title', 'description']
    
    list_editable = ['is_featured']  # Можна редагувати прямо в списку
    
    date_hierarchy = 'release_date'  # Фільтр по даті вгорі
    
    readonly_fields = ['created_at', 'updated_at', 'cover_preview']
    
    fieldsets = (
        ('Основна інформація', {
            'fields': ('title', 'description', 'release_date')
        }),
        ('Spotify', {
            'fields': ('spotify_embed_url',)
        }),
        ('Медіа', {
            'fields': ('cover_image', 'cover_preview')
        }),
        ('Налаштування', {
            'fields': ('is_featured', 'plays_count')
        }),
        ('Системна інформація', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)  # Згорнута секція
        }),
    )
    
    def cover_thumbnail(self, obj):
        """Мініатюра обкладинки в списку"""
        if obj.cover_image:
            return format_html(
                '<img src="{}" width="50" height="50" style="object-fit: cover; border-radius: 5px;" />',
                obj.cover_image.url
            )
        return '-'
    cover_thumbnail.short_description = 'Обкладинка'
    
    def cover_preview(self, obj):
        """Попередній перегляд обкладинки"""
        if obj.cover_image:
            return format_html(
                '<img src="{}" width="300" style="border-radius: 10px;" />',
                obj.cover_image.url
            )
        return 'Обкладинка не завантажена'
    cover_preview.short_description = 'Попередній перегляд'


# ================================
# 2. ПОДІЇ
# ================================
@admin. register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = [
        'title', 
        'event_date', 
        'city', 
        'venue',
        'ticket_price',
        'is_sold_out',
        'is_past',
        'poster_thumbnail'
    ]
    
    list_filter = ['city', 'is_sold_out', 'is_past', 'event_date']
    
    search_fields = ['title', 'venue', 'city']
    
    list_editable = ['is_sold_out']
    
    date_hierarchy = 'event_date'
    
    readonly_fields = ['is_past', 'created_at', 'poster_preview']
    
    fieldsets = (
        ('Інформація про подію', {
            'fields':  ('title', 'description', 'event_date')
        }),
        ('Локація', {
            'fields':  ('city', 'venue', 'address')
        }),
        ('Квитки', {
            'fields': ('ticket_price', 'ticket_link', 'is_sold_out')
        }),
        ('Постер', {
            'fields':  ('poster_image', 'poster_preview')
        }),
        ('Системна інформація', {
            'fields': ('is_past', 'created_at'),
            'classes': ('collapse',)
        }),
    )
    
    def poster_thumbnail(self, obj):
        if obj.poster_image:
            return format_html(
                '<img src="{}" width="50" height="50" style="object-fit: cover; border-radius: 5px;" />',
                obj.poster_image.url
            )
        return '-'
    poster_thumbnail.short_description = 'Постер'
    
    def poster_preview(self, obj):
        if obj.poster_image:
            return format_html(
                '<img src="{}" width="300" style="border-radius: 10px;" />',
                obj.poster_image.url
            )
        return 'Постер не завантажений'
    poster_preview.short_description = 'Попередній перегляд'


# ================================
# 3. ГАЛЕРЕЯ
# ================================
@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = [
        'image_thumbnail',
        'caption', 
        'category', 
        'event',
        'order', 
        'is_visible',
        'uploaded_at'
    ]
    
    list_filter = ['category', 'is_visible', 'uploaded_at']
    
    search_fields = ['caption']
    
    list_editable = ['order', 'is_visible', 'category']
    
    readonly_fields = ['uploaded_at', 'image_preview']
    
    autocomplete_fields = ['event']  # Пошук події по назві
    
    def image_thumbnail(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" width="80" height="80" style="object-fit: cover; border-radius: 5px;" />',
                obj.image.url
            )
        return '-'
    image_thumbnail.short_description = 'Фото'
    
    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" width="400" style="border-radius: 10px;" />',
                obj.image.url
            )
        return 'Зображення не завантажене'
    image_preview.short_description = 'Попередній перегляд'


# ================================
# 4. КОНТАКТНІ ПОВІДОМЛЕННЯ
# ================================
@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = [
        'name', 
        'email', 
        'subject', 
        'created_at',
        'is_read',
        'is_replied',
        'colored_status'
    ]
    
    list_filter = ['is_read', 'is_replied', 'created_at']
    
    search_fields = ['name', 'email', 'subject', 'message']
    
    readonly_fields = ['name', 'email', 'subject', 'message', 'created_at']
    
    list_editable = ['is_read', 'is_replied']
    
    date_hierarchy = 'created_at'
    
    fieldsets = (
        ('Інформація відправника', {
            'fields':  ('name', 'email', 'created_at')
        }),
        ('Повідомлення', {
            'fields': ('subject', 'message')
        }),
        ('Статус', {
            'fields':  ('is_read', 'is_replied', 'admin_notes')
        }),
    )
    
    def colored_status(self, obj):
        """Кольоровий статус"""
        if obj.is_replied:
            color = 'green'
            text = '✓ Відповіли'
        elif obj.is_read:
            color = 'orange'
            text = '👁 Прочитано'
        else:
            color = 'red'
            text = '✉ Нове'
        
        return format_html(
            '<span style="color: {}; font-weight: bold;">{}</span>',
            color, text
        )
    colored_status.short_description = 'Статус'
    
    # Дія:  позначити як прочитане
    actions = ['mark_as_read', 'mark_as_replied']
    
    def mark_as_read(self, request, queryset):
        updated = queryset.update(is_read=True)
        self.message_user(request, f'{updated} повідомлень позначено як прочитані')
    mark_as_read.short_description = 'Позначити як прочитані'
    
    def mark_as_replied(self, request, queryset):
        updated = queryset.update(is_replied=True, is_read=True)
        self.message_user(request, f'{updated} повідомлень позначено як відповіли')
    mark_as_replied.short_description = 'Позначити як відповіли'


# ================================
# 5. NEWSLETTER
# ================================
@admin. register(NewsletterSubscriber)
class NewsletterSubscriberAdmin(admin.ModelAdmin):
    list_display = ['email', 'subscribed_at', 'is_active']
    
    list_filter = ['is_active', 'subscribed_at']
    
    search_fields = ['email']
    
    list_editable = ['is_active']
    
    date_hierarchy = 'subscribed_at'
    
    readonly_fields = ['subscribed_at']
    
    actions = ['export_emails']
    
    def export_emails(self, request, queryset):
        """Експорт email-адрес"""
        emails = [sub.email for sub in queryset if sub.is_active]
        self.message_user(request, f'Активних email:  {", ".join(emails)}')
    export_emails.short_description = 'Експортувати активні email'


# ================================
# 6. МЕРЧ
# ================================
@admin.register(MerchItem)
class MerchItemAdmin(admin. ModelAdmin):
    list_display = [
        'name',
        'category',
        'size',
        'price',
        'stock',
        'in_stock_badge',
        'is_available',
        'image_thumbnail'
    ]
    
    list_filter = ['category', 'size', 'is_available']
    
    search_fields = ['name', 'description']
    
    list_editable = ['price', 'stock', 'is_available']
    
    readonly_fields = ['created_at', 'image_preview']
    
    fieldsets = (
        ('Основна інформація', {
            'fields': ('name', 'description', 'category', 'size')
        }),
        ('Ціна і наявність', {
            'fields': ('price', 'stock', 'is_available')
        }),
        ('Зображення', {
            'fields':  ('image', 'image_preview')
        }),
        ('Посилання', {
            'fields': ('purchase_link',)
        }),
    )
    
    def in_stock_badge(self, obj):
        if obj.in_stock:
            return format_html('<span style="color: green;">✓ В наявності</span>')
        return format_html('<span style="color: red;">✗ Немає</span>')
    in_stock_badge.short_description = 'Наявність'
    
    def image_thumbnail(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" width="50" height="50" style="object-fit: cover; border-radius: 5px;" />',
                obj.image.url
            )
        return '-'
    image_thumbnail.short_description = 'Зображення'
    
    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" width="300" style="border-radius: 10px;" />',
                obj.image.url
            )
        return 'Зображення не завантажене'
    image_preview.short_description = 'Попередній перегляд'


# Налаштування назви адмін-панелі
admin.site.site_header = "IHATESPEECH Admin"
admin.site.site_title = "IHATESPEECH"
admin.site.index_title = "Панель керування"