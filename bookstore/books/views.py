from django.shortcuts import get_object_or_404, render
from django.contrib.auth.decorators import login_required

from .forms import BookSearchForm
from .models import Book


def home(request):
    books = Book.objects.all()
    form = BookSearchForm(request.GET or None)

    if form.is_valid():
        q = form.cleaned_data.get('q')
        category = form.cleaned_data.get('category')
        min_price = form.cleaned_data.get('min_price')
        max_price = form.cleaned_data.get('max_price')

        if q:
            books = books.filter(title__icontains=q)
        if category:
            books = books.filter(category=category)
        if min_price is not None:
            books = books.filter(price__gte=min_price)
        if max_price is not None:
            books = books.filter(price__lte=max_price)

    return render(request, 'home.html', {'books': books, 'form': form})


def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    return render(request, 'book_detail.html', {'book': book})


@login_required
def admin_book_list(request):
    if not request.user.is_staff:
        return render(request, 'error.html', {'message': 'Access denied'}, status=403)
    books = Book.objects.all()
    return render(request, 'admin_book_list.html', {'books': books})
