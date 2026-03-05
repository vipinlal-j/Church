from django.shortcuts import render
from .models import announcements, gallery, Donation, form_announcements, Nercha
import razorpay
from django.conf import settings
from django.http import JsonResponse
import json
from .models import donation_trans
from django.shortcuts import get_object_or_404
from church_DB.models import House
from django.db.models import Q


def order_success(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)

            donation_title = data.get('donation_title')
            # Retrieve the corresponding Donation object (assuming a unique donation title)
            donation_instance = get_object_or_404(Donation, title__iexact=donation_title)

            # Create and save the transaction record
            transaction = donation_trans.objects.create(
                donation=donation_instance,
                donor_name=data.get('donor_name'),
                donor_email=data.get('donor_email'),
                razorpay_payment_id=data.get('razorpay_payment_id'),
                razorpay_order_id=data.get('razorpay_order_id'),
                donor_phone=data.get('donor_phone'),
                amount=int(data.get('amount')),
                payment_status="Completed"
            )

            transaction.save()

            return JsonResponse({'success': True, 'message': 'Transaction saved successfully!'})
        except Donation.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Donation not found.'}, status=400)
        except Exception as e:
            print(f"Error in order_success view: {e}")
            return JsonResponse({'success': False, 'error': str(e)}, status=500)
    return JsonResponse({'success': False, 'error': 'Invalid request method.'}, status=400)

def create_order(request):
    if request.method == 'POST':
        try:
            # Extract amount from request
            data = json.loads(request.body)
            amount = int(data['amount'])

            # Create Razorpay order
            client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))
            amount_in_paise = amount * 100  # Convert to paise (1 INR = 100 paise)

            order = client.order.create(dict(
                amount=amount_in_paise,
                currency='INR',
                payment_capture='1'
            ))

            return JsonResponse({'order_id': order['id']})

        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
    return JsonResponse({'error': 'Invalid request method'}, status=400)


def custom_404(request, exception):
    return render(request, '404.html', status=404 )

def home(request):
    filter_name = request.GET.get('filter_name','')

    announcement = announcements.objects.all()
    three_images = gallery.objects.all().order_by('-id')[:3]
    form_announce = form_announcements.objects.all()
    donation = Donation.objects.order_by('-id')
    images = gallery.objects.all()
    paris_info = House.objects.all()
    nercha = Nercha.objects.order_by('-id')

    if filter_name:
        paris_info = paris_info.filter(
            Q(unit__unit_name__icontains=filter_name) |
            Q(house_name__icontains=filter_name) |
            Q(father_name__icontains=filter_name) |
            Q(contact_number__icontains=filter_name) |
            Q(mother_name__icontains=filter_name)
        )


    context = {
        "announcement":announcement,
        "three_images":three_images,
        "form_announce":form_announce,
        "donation":donation,
        "RAZORPAY_KEY_ID":settings.RAZORPAY_KEY_ID,
        "images":images,
        "paris_info":paris_info,
        "nercha":nercha,

    }

    return render(request, 'base.html' , context)

