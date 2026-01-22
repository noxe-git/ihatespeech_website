from django.db import models
from django.utils import timezone
from django.urls import reverse

# Create your models here.

class Track(models.Model):
    """Музичні треки з можливістю вбудовування Spotify"""
    
    title = models.CharField(
        max_length=200,
        verbose_name='Назва треку'
    )
    
    description = models.TextField(
        verbose_name='опис',
        help_text='Короткий опис треку',
    )
    
    spotify_embed_url = models.TextField(
        verbose_name='Spotify Embed URL',
        max_length=500,
        help_text='Вставте URL для вбудовування Spotify (отримується через "Поділитися" → "Вбудувати трек")',
        blank=True
    )
    
    cover_image = models.ImageField(
        upload_to='tracks/covers/',
        verbose_name='Обкладинка',
        blank=True,
        null=True
    )
    
    release_date = models.DateField(
        verbose_name='Дата випуску',
        default=timezone.now
    )
    
    is_featured = models.BooleanField(
        default=False,
        verbose_name='Виділений трек',
        help_text='Показувати на головній сторінці? '
    )
    
    plays_count = models.IntegerField(
        default=0,
        verbose_name='Кількість прослуховувань'
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta: 
        verbose_name = 'Трек'
        verbose_name_plural = 'Треки'
        ordering = ['-release_date']  # Сортування:  нові → старі
    
    def __str__(self):
        """Що показувати в адмін-панелі"""
        return self.title
    
    def get_absolute_url(self):
        """URL для детальної сторінки треку"""
        return reverse('track-detail', kwargs={'pk': self. pk})
    
    @property
    def embed_html(self):
        """Генерує HTML iframe для вбудовування Spotify треку"""
        if not self.spotify_embed_url:
            return ''
        
        # Якщо це вже повна HTML (містить <iframe), повертаємо як є
        if '<iframe' in self.spotify_embed_url:
            return self.spotify_embed_url
        
        # Якщо це просто URL, конвертуємо в iframe HTML
        return f'<iframe style="border-radius:12px" src="{self.spotify_embed_url}" width="100%" height="352" frameBorder="0" allowfullscreen="" allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture" loading="lazy"></iframe>'


# ================================
# 2. МОДЕЛЬ: ПОДІЯ/КОНЦЕРТ
# ================================
class Event(models.Model):
    """Майбутні концерти та виступи"""
    
    CITY_CHOICES = [
        ('kyiv', 'Київ'),
        ('lviv', 'Львів'),
        ('odesa', 'Одеса'),
        ('kharkiv', 'Харків'),
        ('dnipro', 'Дніпро'),
        ('other', 'Інше місто'),
    ]
    
    title = models.CharField(
        max_length=300,
        verbose_name='Назва події'
    )
    
    description = models.TextField(
        verbose_name='Опис',
        blank=True
    )
    
    event_date = models.DateTimeField(
        verbose_name='Дата і час події'
    )
    
    city = models.CharField(
        max_length=50,
        choices=CITY_CHOICES,
        default='kyiv',
        verbose_name='Місто'
    )
    
    venue = models.CharField(
        max_length=200,
        verbose_name='Місце проведення',
        help_text='Назва клубу/залу'
    )
    
    address = models.CharField(
        max_length=300,
        verbose_name='Адреса',
        blank=True
    )
    
    ticket_price = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        verbose_name='Ціна квитка (грн)',
        blank=True,
        null=True,
        help_text='Залиште пустим якщо безкоштовний вхід'
    )
    
    ticket_link = models.URLField(
        verbose_name='Посилання на квитки',
        blank=True,
        help_text='URL для покупки квитків'
    )
    
    poster_image = models.ImageField(
        upload_to='events/posters/',
        verbose_name='Постер події',
        blank=True,
        null=True
    )
    
    is_sold_out = models.BooleanField(
        default=False,
        verbose_name='Розпродано'
    )
    
    is_past = models.BooleanField(
        default=False,
        verbose_name='Подія минула',
        help_text='Автоматично встановлюється після дати події'
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Подія'
        verbose_name_plural = 'Події'
        ordering = ['event_date']  # Найближчі першими
    
    def __str__(self):
        return f"{self.title} - {self.event_date. strftime('%d. %m.%Y')}"
    
    def save(self, *args, **kwargs):
        """Автоматично позначати минулі події"""
        if self.event_date < timezone.now():
            self.is_past = True
        super().save(*args, **kwargs)


# ================================
# 3. МОДЕЛЬ:  ЗОБРАЖЕННЯ ГАЛЕРЕЇ
# ================================
class GalleryImage(models.Model):
    """Фотографії з концертів та фотосесій"""
    
    CATEGORY_CHOICES = [
        ('concert', 'Концерт'),
        ('studio', 'Студія'),
        ('photoshoot', 'Фотосесія'),
        ('backstage', 'Backstage'),
        ('other', 'Інше'),
    ]
    
    image = models.ImageField(
        upload_to='gallery/%Y/%m/',  # gallery/2024/01/photo.jpg
        verbose_name='Зображення'
    )
    
    caption = models.CharField(
        max_length=200,
        verbose_name='Підпис',
        blank=True,
        help_text='Короткий опис фото'
    )
    
    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES,
        default='concert',
        verbose_name='Категорія'
    )
    
    event = models.ForeignKey(
        Event,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='photos',
        verbose_name='Пов\'язана подія'
    )
    
    order = models.IntegerField(
        default=0,
        verbose_name='Порядок показу',
        help_text='Менше число = вище в списку'
    )
    
    is_visible = models.BooleanField(
        default=True,
        verbose_name='Показувати на сайті'
    )
    
    uploaded_at = models.DateTimeField(auto_now_add=True)
    
    class Meta: 
        verbose_name = 'Фото галереї'
        verbose_name_plural = 'Фото галереї'
        ordering = ['order', '-uploaded_at']
    
    def __str__(self):
        return self.caption or f"Фото {self.id}"


# ================================
# 4. МОДЕЛЬ: КОНТАКТНІ ПОВІДОМЛЕННЯ
# ================================
class ContactMessage(models.Model):
    """Повідомлення з контактної форми"""
    
    name = models.CharField(
        max_length=100,
        verbose_name='Ім\'я'
    )
    
    email = models.EmailField(
        verbose_name='Email'
    )
    
    subject = models.CharField(
        max_length=200,
        verbose_name='Тема',
        default='Загальне питання'
    )
    
    message = models.TextField(
        verbose_name='Повідомлення'
    )
    
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата отримання'
    )
    
    is_read = models.BooleanField(
        default=False,
        verbose_name='Прочитано'
    )
    
    is_replied = models.BooleanField(
        default=False,
        verbose_name='Відповіли'
    )
    
    admin_notes = models.TextField(
        blank=True,
        verbose_name='Нотатки адміністратора',
        help_text='Внутрішні нотатки (не видно користувачу)'
    )
    
    class Meta:
        verbose_name = 'Повідомлення'
        verbose_name_plural = 'Повідомлення'
        ordering = ['-created_at']  # Нові першими
    
    def __str__(self):
        return f"{self.name} - {self. subject}"


# ================================
# 5. МОДЕЛЬ:  ПІДПИСКА НА NEWSLETTER
# ================================
class NewsletterSubscriber(models.Model):
    """Email-підписники для розсилки новин"""
    
    email = models.EmailField(
        unique=True,
        verbose_name='Email'
    )
    
    subscribed_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата підписки'
    )
    
    is_active = models.BooleanField(
        default=True,
        verbose_name='Активна підписка'
    )
    
    class Meta:
        verbose_name = 'Підписник'
        verbose_name_plural = 'Підписники'
        ordering = ['-subscribed_at']
    
    def __str__(self):
        return self.email


# ================================
# 6. МОДЕЛЬ:  МЕРЧ (ТОВАРИ)
# ================================
class MerchItem(models.Model):
    """Мерч для продажу"""
    
    CATEGORY_CHOICES = [
        ('tshirt', 'Футболка'),
        ('hoodie', 'Худі'),
        ('cap', 'Кепка'),
        ('poster', 'Постер'),
        ('sticker', 'Стікери'),
        ('vinyl', 'Вініл'),
        ('other', 'Інше'),
    ]
    
    SIZE_CHOICES = [
        ('xs', 'XS'),
        ('s', 'S'),
        ('m', 'M'),
        ('l', 'L'),
        ('xl', 'XL'),
        ('xxl', 'XXL'),
        ('universal', 'Універсальний'),
    ]
    
    name = models.CharField(
        max_length=200,
        verbose_name='Назва товару'
    )
    
    description = models.TextField(
        verbose_name='Опис',
        blank=True
    )
    
    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES,
        default='tshirt',
        verbose_name='Категорія'
    )
    
    size = models.CharField(
        max_length=20,
        choices=SIZE_CHOICES,
        default='universal',
        verbose_name='Розмір'
    )
    
    price = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        verbose_name='Ціна (грн)'
    )
    
    image = models.ImageField(
        upload_to='merch/',
        verbose_name='Зображення товару'
    )
    
    stock = models.IntegerField(
        default=0,
        verbose_name='Кількість на складі'
    )
    
    is_available = models.BooleanField(
        default=True,
        verbose_name='Доступний для покупки'
    )
    
    purchase_link = models.URLField(
        blank=True,
        verbose_name='Посилання для покупки',
        help_text='Наприклад, посилання на Rozetka або Instagram'
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Товар'
        verbose_name_plural = 'Товари'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.name} ({self.size})"
    
    @property
    def in_stock(self):
        """Чи є товар в наявності"""
        return self.stock > 0 and self.is_available