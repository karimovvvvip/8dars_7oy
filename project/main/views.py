from django.contrib.admin.templatetags.admin_list import pagination
from django.http import HttpRequest
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect
from .models import Ad, Category, Comment, BookMark
from .forms import AdForm, CommentForm
from django.contrib import messages
from django.core.paginator import Paginator


def adversting(request):
    categories = Category.objects.all()
    ads = Ad.objects.all()
    if request.user.is_authenticated:

        if request.GET.get('ads'):
            ads = []
            bookmarks = BookMark.objects.filter(user=request.user)
            for bookmark in bookmarks:
                ad = bookmark.ad
                ad.like =True
                ads.append(ad)
        else:
            ads = Ad.objects.all()
            for ad in ads:
                res = ad.bookmark_set.filter(user=request.user).exists()
                if res :
                    ad.like = True
    else:
        ads = Ad.objects.all()

    paginator = Paginator(ads, 3)
    page = paginator.page(request.GET.get('page', 1))

    context ={
        'page': page,
        'categories' : categories,
        'ads' : ads,
    }

    return render(request, 'main/index.html',  context)

def ad_detail(request, pk):
    ad = get_object_or_404(Ad, pk=pk)
    comments = Comment.objects.filter(ad=ad).order_by('-created')
    context = {
        'ad': ad,
        'form': CommentForm(),
        'comments': comments,
    }
    return render(request, 'main/detail.html', context)


def ad_by_category(request, category_id):
    categories = Category.objects.all()
    ads = Ad.objects.filter(category_id=category_id)

    context = {
        'categories': categories,
        'ads': ads,
    }

    return render(request, 'main/index.html', context)

def ad_create(request):
    if request.user.is_staff:

        if request.method == 'POST':
            form = AdForm(data=request.POST, files=request.FILES)
            if form.is_valid():
                form.save()
                messages.success(request, "Kitob muvaffaqiyatli qoshildi!!!")
                return redirect('ad')
        else:
            form = AdForm()
        return render(request, 'main/add_ad.html', {'form': form})
    else:
        return redirect('ad')


def ad_update(request, pk):
    if request.user.is_staff:
        ad = get_object_or_404(Ad,pk=pk)
        if request.method == 'POST':
            form = AdForm(data=request.POST, files=request.FILES, instance=ad)
            if form.is_valid():
                form.save()
                return redirect('ad')
        else:
            form = AdForm(instance=ad)
        return render(request, 'main/add_ad.html', {'form': form})
    else:
        return redirect('ad')



def ad_delete(request, pk):
    if request.user.is_staff:
        ad = get_object_or_404(Ad, pk=pk)

        if request.method == 'POST':
            ad.delete()
            messages.success(request, "elon muvafaqiyatli ochirildi")
            return redirect('ad')
        messages.error(request, 'Shu eloni aniq ochirmoqchimisz')
        return render(request, 'main/ad_confirm_delete.html', {'ad': ad})
    else:
        return redirect('ad')


def create_comment(request, ad_id):
    ad = get_object_or_404(Ad, pk=ad_id)
    if request.user.is_authenticated:
        if request.method == 'POST':
            form = CommentForm(request.POST)
            if form.is_valid():
                comment = form.save(commit=False)
                comment.ad = ad
                comment.user = request.user
                comment.save()

        return redirect('ad_detail', pk=ad_id)
    else:
        return redirect('home')


@login_required(login_url='ad')

def update_comment(request: HttpRequest, ad_id: int, comment_id: int):
    comment = Comment.objects.get(pk=comment_id)
    if comment.user == request.user:

        if request.method == 'POST':
            form = CommentForm(data=request.POST, instance=comment)
            if form.is_valid():
                comment = form.save(commit=False)
                comment.edited = True
                comment.save()
                return redirect('ad_detail', pk=comment.ad.id)

        else:
            form = CommentForm(instance=comment)
        context = {
            'form': form
        }
    else:
        return ('ad')

    return render(request, 'main/update_commet.html', context)


@login_required(login_url='ad')
def delete_comment(request: HttpRequest, comment_id: int, ad_id:int):
    comment =  get_object_or_404(Comment, pk=comment_id)
    if comment.user == request.user or  request.user.is_superuser:
        comment.delete()
    return redirect('ad_detail', pk=ad_id)


@login_required(login_url='home')
def add_bookmark(request: HttpRequest, ad_id):
    ad = get_object_or_404(Ad, pk=ad_id)
    bookmark, created = BookMark.objects.get_or_create(ad=ad, user=request.user)
    if not created:
        bookmark.delete()
    current_page = request.META.get('HTTP_REFERER', 'home')
    return redirect(current_page)


