from pickletools import markobject

from django import forms
from django.contrib import admin
from django.db import models
from django.utils.safestring import mark_safe

from .models import Category, Ad, BookMark, Organization, Author, Comment

admin.site.site_header = "ElonUz"
admin.site.site_title = "ElonUz"
admin.site.login_template = "admin/login.html"
admin.site.logout_template = "admin/logout.html"

class CommentInline(admin.TabularInline):
    model = Comment
    extra = 0
    exclude = ('user',)
    readonly_fields = ('edited',)
    formfield_overrides = {
        models.TextField: {
            'widget': forms.Textarea(attrs={
                'rows':3,
                'cols':40,
            })
        }
    }
@admin.register(Ad)
class AdAdmin(admin.ModelAdmin):
    list_display = ('title', 'description','price' ,'category', 'get_image','get_video',  'organization', 'ha_yoq', 'make_chegirma', 'organization', 'created_at', )
    list_filter = ('category',)
    list_display_links = ('title',)
    list_editable = ('category',)
    search_fields = ('title','description','category__name', )
    save_on_top = True
    readonly_fields = ('views',)
    inlines = [
        CommentInline
    ]
    # fields = (
    #     ('title', 'description',),
    #     ('price','category',),
    #     ('image', 'organization'),
    # )
    # fieldsets = [
    #     (
    #         None,
    #         {
    #             'fields':['title', 'description',],
    #             'classes':['collapse'],
    #             'description':"Asosiy  bolim bu"
    #         }
    #     ),
    #     (
    #         "Narx",
    #         {
    #             'fields':['price',]
    #         }
    #     ),
    #     (
    #         'Bolim',
    #         {
    #             'fields':['category', 'image']
    #         }
    #     )
    #
    # ]

    @admin.display(description="Rasmi")
    def get_image(self, ad):
        if ad.image:
            return mark_safe(
                f'<img src="{ad.image.url}"width=80px>'
            )
        else:
            return '-'


    @admin.display(description="Video")
    def get_video(self, ad):
        if ad.video:
            return mark_safe(
                f'<video src  ="{ad.video.url}"width=80px'
            )
        else:
            return '-'

    @admin.display(boolean=True)
    def ha_yoq(self, obj):
        return True

    @admin.display(description="10% chegrima")
    def make_chegirma(self, ad):
        return ad.price - (ad.price *10 ) / 100

    def save_formset(self, request, form, formset, change):
        instances = formset.save(commit=False)
        for obj in instances:
            if not obj.user:
                obj.user = request.user
            obj.save()
        formset.save_m2m()


    # get_image.short_description = "Rasmi"

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    pass

@admin.register(BookMark)
class BookMarkAdmin(admin.ModelAdmin):
    pass

@admin.register(Organization)
class OrganizationAdmin(admin.ModelAdmin):
    pass

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    pass


