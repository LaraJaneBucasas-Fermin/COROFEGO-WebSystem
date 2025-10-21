from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
import json 
from django.views.decorators.csrf import csrf_exempt # Imported for the fix
from django.views.decorators.http import require_POST


def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def notification(request):
    return render(request, 'notification.html')

# --- FIX: SECURITY CHECKS REMOVED ---
# This function is now a simple, security-free GET request handler.
@csrf_exempt
def AddCart(request):
    # Check if the request is an AJAX POST request from the frontend
    if request.method == 'POST':
        try:
            # Load the JSON data sent from the frontend
            data = json.loads(request.body)
            product_id = data.get('product_id')
            quantity = data.get('quantity')
            
            # Print to the console (backend server) to confirm data reception
            print(f"✅ Received POST request: Adding Product ID {product_id} with Quantity {quantity} to cart.")
            
            # Return a JSON success response (Status 200/OK)
            # This is what the frontend JavaScript expects to successfully run the local storage logic.
            return JsonResponse({'message': 'Item added successfully', 'product_id': product_id}, status=200)

        except json.JSONDecodeError:
            # If the body isn't valid JSON
            return JsonResponse({'message': 'Invalid JSON in request body'}, status=400)
        
    # Handle the simple GET request for the page redirect (e.g., if a user navigates directly to /add-to-cart/)
    print("AddCart accessed successfully via simple GET redirect.")
    return render(request, 'addCart.html')

def Help(request):
    return render(request, 'help.html')

def login(request):
    return render(request, 'login.html')

def MenCloths(request):
    return render(request, 'Men_Cloths.html')

def WomenCloths(request):
    return render(request, 'Women_Cloths.html')

def profile(request):
    return render(request, 'profile.html')

def voucher(request):
    return render(request, 'voucher.html')

def purchased(request):
    return render(request, 'purchased.html')