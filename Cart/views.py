from django.shortcuts import render,redirect,get_object_or_404
from store.models  import Product
from .models import Cart,Cartitem
from django.http import HttpResponse
from django.core.exceptions import ObjectDoesNotExist


#product_name

# Create your views here.
def _cart_id(request):
    cart=request.session.session_key
    if not cart:
        cart = request.session.create()
    return cart



def add_cart(request, product_id):
    product = Product.objects.get(id=product_id)

    try:
        cart = Cart.objects.get(cart_id=_cart_id(request))  # get existing cart
    except Cart.DoesNotExist:
        cart = Cart.objects.create(cart_id=_cart_id(request))  # create new cart

    # now cart always exists
    try:
        cart_item = Cartitem.objects.get(product=product, cart=cart)
        cart_item.quantity += 1
        cart_item.save()
    except Cartitem.DoesNotExist:
        cart_item = Cartitem.objects.create(
            product=product,
            quantity=1,
            cart=cart,
        )
    
    # return HttpResponse(cart_item.quantity)
    # exit()
    return redirect('cart')

    

# def remove_cart(request,product_id):
#     cart.objects.get(_cart_id=cart_id(request))
#     product=get_object_or_404(product, id=product_id)
#     cart_item=Cartitem.objects.get(product=product, cart=cart)
#     if cart_item.quantity>1:
#         cart_item.quantity -=1
#         cart_item.save()
#     else:
#         cart_item.delete()
#     return redirect('cart')

def remove_cart(request, product_id):
    cart = Cart.objects.get(cart_id=_cart_id(request))
    product = get_object_or_404(Product, id=product_id)

    try:
        cart_item = Cartitem.objects.get(product=product, cart=cart)
        if cart_item.quantity > 1:
            cart_item.quantity -= 1
            cart_item.save()
        else:
            cart_item.delete()
    except Cartitem.DoesNotExist:
        pass

    return redirect('cart')


# def remove_cart_item(request,product_id):
#     cart=cart.objects.get(cart_id=cart_id(request))
#     product=get_object_or_404(Product,id=product_id)
#     cart_item=Cartitem.objects.get(product=product,cart=cart)
#     cart_item.delete()
#     return redirect('cart')

def remove_cart_item(request, product_id):
    cart = Cart.objects.get(cart_id=_cart_id(request))   # ✅ use model, not variable
    product = get_object_or_404(Product, id=product_id)
    
    try:
        cart_item = Cartitem.objects.get(product=product, cart=cart)
        cart_item.delete()
    except Cartitem.DoesNotExist:
        pass
    
    return redirect('cart')
def cart(request):
    total = 0
    quantity = 0
    cart_items = []

    try:
        cart = Cart.objects.get(cart_id=_cart_id(request))
        cart_items = Cartitem.objects.filter(cart=cart, is_active=True)
        for item in cart_items:
            total += (item.product.price * item.quantity)
            quantity += item.quantity
        tax=(2*total)/100
        grand_total = total + tax
    except ObjectDoesNotExist:
        pass

    context = {
        'total': total,
        'quantity': quantity,
        'cart_items': cart_items,
        'tax':tax,
        'grand_total':grand_total,# ✅ pass the queryset
    }
    return render(request, 'store/cart.html', context)



