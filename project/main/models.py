from django.db import models
from django.core.validators import FileExtensionValidator, MaxValueValidator, MinValueValidator
from django.contrib.auth.models import User


class Author(models.Model):

    MILD = [
        ('mild_a', "Miloddan avalgi "),
        ('mild', 'Milodiy')

    ]

    full_name = models.CharField(max_length=255 , verbose_name="Ism")
    addrres = models.CharField(max_length=255, null=True, blank=True, verbose_name="manzil")
    birth_year = models.PositiveSmallIntegerField(verbose_name="tug\'ilgan yil")
    died_year = models.PositiveSmallIntegerField(null=True, blank=True, help_text="Tirik bolsa yil kirtimang", verbose_name="Vafot etgan yil")
    mild = models.CharField(choices=MILD, default='mild', verbose_name='Milod')

    def __str__(self):
        return self.full_name

    class Meta:
        verbose_name = "Muallif  "
        verbose_name_plural = "Mualliflar"
        ordering = ('-pk',)


class Organization(models.Model):
    name = models.CharField(max_length=255, unique=True)
    address = models.CharField(max_length=150)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Tashkilot "
        verbose_name_plural = "Tashkilotlar"
        ordering = ('-pk',)

class Category(models.Model):
    name = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return f"{self.name}"

    class Meta:
        verbose_name = "Kategoriya"
        verbose_name_plural = "Kategoriyalar"
        ordering = ('-pk',)


class Ad(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    price = models.DecimalField(max_digits=10 ,decimal_places=2)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    views = models.IntegerField(default=0)
    image = models.ImageField(upload_to="images/", null=True, blank=True)
    video = models.FileField(upload_to='videos/', null=True, blank=True,
                             validators=[FileExtensionValidator(['mp4', 'avi', 'mov'])])
    author = models.ManyToManyField(Author, related_name='Ads')
    organization = models.ForeignKey(Organization, on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    def __repr__(self):
        return f"Pk: {self.pk}. Name: {self.title}"

    class Meta:
        verbose_name = "Reklama  "
        verbose_name_plural = "Reklamalar"
        ordering = ('-created_at',)



class Comment(models.Model):
    text = models.TextField(max_length=500)
    created = models.DateTimeField(auto_now_add=True)
    ad = models.ForeignKey(Ad, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    edited = models.BooleanField(default=False)

    def __str__(self):
        return self.user.username

    def __repr__(self):
        return f"Pk: {self.pk}. {self.text}"

    class Meta:
        verbose_name = "Koment  "
        verbose_name_plural = "Komentariyalar"
        ordering = ('-created',)

    def save(self, *args, **kwargs):
        if self.pk:
            old = Comment.objects.get(pk=self.pk)
            if old.text != self.text:
                self.edited =True
        super().save(*args,**kwargs)


class BookMark(models.Model):
    ad = models.ForeignKey(Ad, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.user.username} -> {self.ad.title}"


