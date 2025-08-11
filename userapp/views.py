from django.shortcuts import render
from Bookapp.models import Book,Cart,CartItem
from django.core.paginator import Paginator, EmptyPage
from django.db.models import Q
from django.shortcuts import render, redirect
from django.contrib import auth
import stripe
from audioop import reverse
from accountapp.models import Userprofile
from django.conf import settings
from django.contrib import messages
from django.urls import reverse
# Create your views here.
def listbook(request):
    books = Book.objects.all()
    username = request.session.get('username')

    paginator = Paginator(books, 4)
    page_number = request.GET.get('page')

    try:
        page = paginator.get_page(page_number)
    except EmptyPage:
        page = paginator.page(paginator.num_pages)

    return render(request, 'user/userlistview.html', {
        'page': page,
        'books': books,  # Optional, if needed elsewhere
        'username':username
    })

def detailsview(request, book_id):
    book = Book.objects.get(id=book_id)
    return render(request, 'user/userdetailview.html', {'book': book})

def search(request):
    query = None
    books = None

    if 'q' in request.GET:

        query = request.GET.get('q')
        books = Book.objects.filter(Q(title__icontains=query))
    else:
        books = []

    context = {'books': books, 'query': query}
    return render(request, 'user/usersearchview.html', context)

def logout(request):
    auth.logout(request)
    return redirect('accountapp:login1')






def add_to_cart(request, book_id):
    book = Book.objects.get(id=book_id)
    username = request.session.get('username')

    if book.quantity > 0 and username:
        try:
            user = Userprofile.objects.get(username=username)
            cart, created = Cart.objects.get_or_create(user=user)
            cart_item, item_created = CartItem.objects.get_or_create(cart=cart, book=book)

            if item_created:
                cart_item.quantity = 1
            else:
                cart_item.quantity += 1

            cart_item.save()

            # Decrease available stock
            book.quantity -= 1
            book.save()

            messages.success(request, f"Added {book.title} to cart.")
        except Userprofile.DoesNotExist:
            messages.error(request, 'User profile not found.')
    else:
        messages.warning(request, 'User not logged in or book out of stock.')

    return redirect('userapp:viewcart')

def viewCart(request):
    username = request.session.get('username')

    try:
        user = Userprofile.objects.get(username=username)
        cart, created = Cart.objects.get_or_create(user=user)
        cart_items = cart.cartitem_set.all()
        total_price = sum(item.book.price * item.quantity for item in cart_items)
        total_items = cart_items.count()
    except Userprofile.DoesNotExist:
        cart_items = []
        total_price = 0
        total_items = 0

    context = {
        'cart_items': cart_items,
        'total_price': total_price,
        'total_items': total_items
    }

    return render(request, 'user/cart.html', context)



def increase_quantity(request, item_id):
    cart_item = CartItem.objects.get(id=item_id)
    book = cart_item.book

    if book.quantity > 0:
        cart_item.quantity += 1
        cart_item.price = cart_item.quantity * book.price
        cart_item.save()

        # Decrease book stock
        book.quantity -= 1
        book.save()

    return redirect('userapp:viewcart')


def decrease_quantity(request, item_id):
    cart_item = CartItem.objects.get(id=item_id)
    book = cart_item.book

    if cart_item.quantity > 1:
        cart_item.quantity -= 1
        cart_item.save()

        # Increase book stock
        book.quantity += 1
        book.save()

    return redirect('userapp:viewcart')

def remove_cart(request, item_id):
    try:
        cart_item = CartItem.objects.get(id=item_id)

        # Replenish book quantity
        book = cart_item.book
        book.quantity += cart_item.quantity
        book.save()

        cart_item.delete()
        messages.success(request, f"Removed {book.title} from cart and replenished stock.")
    except CartItem.DoesNotExist:
        messages.warning(request, 'Item not found in cart.')

    return redirect('userapp:viewcart')


def create_checkout_session(request):
    cart_items=CartItem.objects.all()

    if cart_items:
        stripe.api_key=settings.STRIPE_SECRET_KEY

        if request.method=='POST':

            line_items=[]
            for cart_item in cart_items:
                if cart_item.book:
                    line_item={
                        'price_data':{
                            'currency':'INR',
                            'unit_amount':int(cart_item.book.price * 100),
                            'product_data':{
                                'name':cart_item.book.title
                            },
                        },
                        'quantity':1
                    }
                    line_items.append(line_item)

            if line_items:
                checkout_session = stripe.checkout.Session.create(
                    payment_method_types=['card'],
                    line_items=line_items,
                    mode='payment',
                    success_url=request.build_absolute_uri(reverse('userapp:payment_success')),
                    cancel_url=request.build_absolute_uri(reverse('userapp:payment_cancel'))
                )
                return redirect(checkout_session.url,code=303)

def success(request):
    cart_items=CartItem.objects.all()

    for cart_item in cart_items:
        product=cart_item.book
        if product.quantity >= cart_item.quantity:
            product.quantity-=cart_item.quantity
            product.save()

    cart_items.delete()

    return render(request,'user/success.html')

def cancel(request):
    return render(request,'user/cancel.html')