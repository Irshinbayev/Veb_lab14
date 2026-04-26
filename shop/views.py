from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Category, Product, Review
from .forms import CategoryForm, ProductForm, ReviewForm


def home(request):
    categories = Category.objects.all()
    latest_products = Product.objects.select_related("category").all()[:8]
    return render(request, "home.html", {
        "categories": categories,
        "latest_products": latest_products,
    })


def products(request):
    qs = Product.objects.select_related("category").all()
    categories = Category.objects.all()

    # Filter by category
    category_id = request.GET.get("category")
    if category_id:
        qs = qs.filter(category_id=category_id)

    # Search
    q = request.GET.get("q", "").strip()
    if q:
        qs = qs.filter(name__icontains=q)

    # Sort
    sort = request.GET.get("sort")
    if sort == "price_asc":
        qs = qs.order_by("price")
    elif sort == "price_desc":
        qs = qs.order_by("-price")
    else:
        qs = qs.order_by("-created_at")

    return render(request, "products.html", {
        "products": qs,
        "categories": categories,
    })


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    reviews = product.reviews.all()
    review_form = ReviewForm()
    return render(request, "product_detail.html", {
        "product": product,
        "reviews": reviews,
        "review_form": review_form,
    })


@login_required
def add_review(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == "POST":
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.product = product
            review.save()
            messages.success(request, "Отзыв успешно добавлен!")
            return redirect("product_detail", pk=pk)
        else:
            reviews = product.reviews.all()
            return render(request, "product_detail.html", {
                "product": product,
                "reviews": reviews,
                "review_form": form,
            })
    return redirect("product_detail", pk=pk)


@login_required
def create_category(request):
    if request.method == "POST":
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Категория создана!")
            return redirect("home")
    else:
        form = CategoryForm()

    return render(request, "create_form.html", {
        "form": form,
        "form_title": "Новая категория",
        "form_subtitle": "Добавьте категорию для товаров",
        "submit_label": "Создать категорию",
        "cancel_url": "/",
    })


@login_required
def create_product(request):
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Товар успешно добавлен в каталог!")
            return redirect("products")
    else:
        form = ProductForm()

    return render(request, "create_form.html", {
        "form": form,
        "form_title": "Добавить товар",
        "form_subtitle": "Заполните информацию о новом товаре",
        "submit_label": "Добавить в каталог",
        "cancel_url": "/products/",
    })
