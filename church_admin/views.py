from django.shortcuts import render,redirect
from church_DB.models import House,HouseMember,nephew
from church_user.models import donation_trans
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from .models import Marriage,SignOfConsent,MarriageAdvertisement,KettuKuri
from datetime import datetime
from django.db.models import Q
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.http import HttpResponse
from PIL import Image, ImageDraw, ImageFont
from io import BytesIO
from django.utils.dateparse import parse_date
from datetime import datetime
import openpyxl
from django.db.models import Sum


def sign_of_consent_view(request):
    if request.method == "POST":
        # Save form data to the model
        sign_of_consent = SignOfConsent(
            place=request.POST.get("place-name-soc"),
            date=request.POST.get("data-soc"),
            church_name=request.POST.get("church-name-soc"),
            father_name=request.POST.get("father-name-soc"),
            bride_or_groom_name=request.POST.get("bride-or-groom-name-soc"),
            house_name=request.POST.get("house-name-soc"),
            baptism_name=request.POST.get("baptism-name-soc"),
            father_parent_name=request.POST.get("father-parent-soc"),
            mother_parent_name=request.POST.get("mother-parent-soc"),
            date_of_birth=request.POST.get("date-of-birth-soc"),
            baptism_date_place=request.POST.get("baptism-date-place-soc"),
            date_of_proposed_consent=request.POST.get("date-of-proposed-soc"),
            vacancy_permission=request.POST.get("vacancy-permission-soc"),
        )
        sign_of_consent.save()  # Save to the database

        return redirect("marriage")
    
def marriage_advertisement_view(request):
    if request.method == "POST":
        # Save form data to the model
        marriage_advertisement = MarriageAdvertisement(
            place=request.POST.get("place-name-ma"),
            date=request.POST.get("date-ma"),
            church_name=request.POST.get("church-name-ma"),
            father_name=request.POST.get("father-name-ma"),
            bride_or_groom_name=request.POST.get("bride-or-groom-name-ma"),
            house_name=request.POST.get("house-name-ma"),
            baptism_name=request.POST.get("baptism-name-ma"),
            father_parent_name=request.POST.get("father-parent-ma"),
            mother_parent_name=request.POST.get("mother-parent-ma"),
            date_of_birth=request.POST.get("date-of-birth-ma"),
            baptism_date_place=request.POST.get("baptism-date-place-ma"),
            date_of_proposed_consent=request.POST.get("date-of-proposed-ma"),
            vacancy_permission=request.POST.get("vacancy-permission-ma"),
        )
        marriage_advertisement.save()  # Save to the database

        return redirect("marriage")
    
def kettu_kkuri_view(request):
    if request.method == "POST":
        # Save form data to the model
        kettu_kuri = KettuKuri(
            place=request.POST.get("place-name-kk"),
            date=request.POST.get("date-kk"),
            church_name=request.POST.get("church-name-kk"),
            father_name=request.POST.get("father-name-kk"),
            bride_or_groom_name=request.POST.get("bride-or-groom-name-kk"),
            house_name=request.POST.get("house-name-kk"),
            baptism_name=request.POST.get("baptism-name-kk"),
            father_parent_name=request.POST.get("father-parent-kk"),
            mother_parent_name=request.POST.get("mother-parent-kk"),
            date_of_birth=request.POST.get("date-of-birth-kk"),
            baptism_date_place=request.POST.get("baptism-date-place-kk"),
            date_of_proposed_consent=request.POST.get("date-of-proposed-kk"),
            vacancy_permission=request.POST.get("vacancy-permission-kk"),
        )
        kettu_kuri.save()  # Save to the database

        return redirect("marriage")
    
def donations(request):
    if request.user.is_authenticated :
        donations = donation_trans.objects.all().order_by('-date')

        total = donation_trans.objects.aggregate(total_amount=Sum('amount'))

        total_amount = total['total_amount']


        context = {
            "title":"All Donation Admin Page",
            "data":donations,
            "amount":total_amount,
        }

        return render(request, 'admin-donation.html',context)
    else:
        return redirect(admin_login)

def export_house_details_to_excel(request,pk):
    # Get house details
    house = House.objects.get(id=pk)

    # Get all members of the house
    house_members = HouseMember.objects.filter(house=pk)

    # Get in-law (nephew) details
    nephews = nephew.objects.filter(Q(father_house__id=pk) | Q(mother_house__id=pk))

    # create a new work book 
    workbook = openpyxl.Workbook()
    sheet = workbook.active
    sheet.title = "House Member Details"


    # Set column widths
    column_widths = [20, 50, 20,20, 20,20,20,20]  # Adjust widths as needed
    for i, width in enumerate(column_widths, start=1):
        column_letter = openpyxl.utils.get_column_letter(i)
        sheet.column_dimensions[column_letter].width = width

    # write the headers 
    header =["Name",
             "Type",
             "Age",
             "Gender",
             "Contact Number",
             "Date of Birth",
             "Date of Baptism",
             "Date of Marriage"
             ]
    
    # append the header 
    sheet.append(header)
    sheet.append([
                house.father_name,
                house.member_type,
                f"{house.age}",           
                house.gender,  
                house.contact_number,           
                f"{house.date_of_birth}",
                f"{house.date_of_baptism}",
                f"{house.wedding_date}",
            ])
    sheet.append([
            house.mother_name,
            house.mother_type,
            f"{house.mother_age}",           
            house.mother_gender,  
            house.mother_contact_number,           
            f"{house.mother_date_of_birth}",
            f"{house.mother_date_of_baptism}",
            f"{house.mother_wedding_date}",
        ])

    for member in house_members:
        sheet.append([
            member.name,
            member.type,
            f"{member.age}",           
            member.gender,  
            member.contact_number,           
            f"{member.date_of_birth}",
            f"{member.date_of_baptism}",
            f"{member.wedding_date}",                          
        ])
    for inlaw in nephews:
        sheet.append([
            inlaw.name,
            f"{inlaw.type} of {inlaw.father.name} and {inlaw.mother.name}",
            f"{inlaw.age}",           
            inlaw.gender,  
            "Not Yet",           
            f"{inlaw.date_of_birth}",
            f"{inlaw.date_of_baptism}",
            "Not Yet",                          
        ])
    
    date = datetime.today().strftime('%d %m %Y')
    response = HttpResponse(content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
    response["Content-Disposition"] = 'attachment; filename='f"{sheet.title} {date}.xlsx"''
    workbook.save(response)

    return response

def export_parish_to_excel(request):
    datas = House.objects.all().order_by('unit')

    # create a new work book 
    workbook = openpyxl.Workbook()
    sheet = workbook.active
    sheet.title = "All Parsih house Details"


    # Set column widths
    column_widths = [20, 20, 20,20, 20, 20,20, 20, 20,20, 20, 20,20, 20, 20]  # Adjust widths as needed
    for i, width in enumerate(column_widths, start=1):
        column_letter = openpyxl.utils.get_column_letter(i)
        sheet.column_dimensions[column_letter].width = width

    # write the headers 
    header =["Unit Id",
             "House Name",
             "Father Name",
             "Father Age",
             "Father Number",
             "Father Date of birth",
             "Father Baptism Date",
             "Father Stability Date",
             "Mother Name",
             "Mother Age",
             "Mother Number",
             "Mother Date of birth",
             "Mother Baptism Date",
             "Mother Stability Date",
             "Mother Wedding Date",

             ]
    
    # append the header 
    sheet.append(header)

    # add the datas 
    for data in datas :
        sheet.append([
            data.unit.unit_name,
            data.house_name,
            data.father_name,
            f"{data.age}",
            data.contact_number,
            f"{data.date_of_birth}" ,
            f"{data.date_of_baptism}",
            f"{data.stability_date}",
            data.mother_name,
            f"{data.mother_age}",
            data.mother_contact_number,
            f"{data.mother_date_of_birth}" ,
            f"{data.mother_date_of_baptism}",
            f"{data.mother_stability_date}",
            f"{data.wedding_date}",
        ])
    
    date = datetime.today().strftime('%d %m %Y')

    response = HttpResponse(content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
    response["Content-Disposition"] = 'attachment; filename='f"{sheet.title} {date}.xlsx"''
    workbook.save(response)

    return response

def export_to_excel(request):
    datas = Marriage.objects.all()

    # create a new work book 
    workbook = openpyxl.Workbook()
    sheet = workbook.active
    sheet.title = "All Marriage Details"


    # Set column widths
    column_widths = [20, 20, 20,20, 20, 40,20, 20, 20,20, 20, 20,20, 40, 20,20, 20, 20,20, 20, 20,20, 20, 20,20]  # Adjust widths as needed
    for i, width in enumerate(column_widths, start=1):
        column_letter = openpyxl.utils.get_column_letter(i)
        sheet.column_dimensions[column_letter].width = width

    # write the headers 
    header =["Krama Number",
             "Groom Parish Name",
             "Groom Unit",
             "Groom House Name",
             "Groom Name",
             "Groom Father Name - Groom Mother Name",
             "Groom Date of birth",
             "Groom baptism Date",
             "Bride Parish",
             "Bride Parish Name",
             "Bride Unit",
             "Bride House Name",
             "Bride Name",
             "Bride Father Name - bride Mother Name",
             "Bride Date of birth",
             "Bride baptism Date",
             "First Witness Name",
             "First Witness House",
             "First Witness Parish",
             "Second Witness Name",
             "Second Witness House",
             "Second Witness Parish",
             "Marriage Date",
             "Blessed Father Name",
             "remark",
             ]
    
    # append the header 
    sheet.append(header)

    # add the datas 
    for data in datas :
        sheet.append([
            data.krama_number,
            data.groom_parish_name,
            data.groom_unit,
            data.groom_house_name,
            data.groom_name,
            f"{data.groom_father_name} - {data.groom_mother_name}" ,
            f"{data.groom_date_of_birth}",
            f"{data.groom_baptism_date}",
            data.bride_parish,
            data.bride_parish_name,
            data.bride_unit,
            data.bride_house_name,
            data.bride_name,
            f"{data.bride_father_name} - {data.bride_mother_name}" ,
            f"{data.bride_date_of_birth}",
            f"{data.bride_baptism_date}",
            data.first_witness_name,
            data.first_witness_house,
            data.first_witness_parish,
            data.second_witness_name,
            data.second_witness_house,
            data.second_witness_parish,
            f"{data.marriage_date}",
            data.vaidh_name,
            data.remark,
        ])
    
    date = datetime.today().strftime('%d %m %Y')
    response = HttpResponse(content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
    response["Content-Disposition"] = 'attachment; filename='f"All Marriage Details {date}.xlsx"''
    workbook.save(response)

    return response

def admin_login(request):
    if request.user.is_authenticated :
        return redirect('admin_home')
    else:
        if request.method == 'POST':
            # Get the username and password from POST data
            username = request.POST.get('username')
            password = request.POST.get('password')
            
            # Authenticate the user
            user = authenticate(request, username=username, password=password)
            
            if user is not None: 
                login(request, user)  
                
                # Get the 'next' URL from the request (if it exists)
                next_url = request.GET.get('next')
                
                # Redirect to 'next' URL if it exists, otherwise default to 'home'
                if next_url:
                    return redirect(next_url)
                else:
                    return redirect('admin_home')  # Default to home if no 'next' URL
            else:  # If authentication fails
                error_message = "Invalid username or password."
                return render(request, 'login.html', {'error_message': error_message})
    
        return render(request, 'login.html')  # Render login form when it's a GET request

def generate_sign_of_consent(request, soc_id):
    # Fetch the marriage data based on the ID
    sign_of_consent = get_object_or_404(SignOfConsent, id=soc_id)

    today = datetime.today().strftime('%d %B %y')

    # Path to your certificate template image
    certificate_image_path = "certifciate\\certificates\\sign_of_consent.jpg"  # Update with actual path

    # Open the certificate template image
    img = Image.open(certificate_image_path)
    draw = ImageDraw.Draw(img)

    # Define font and size (you can adjust the font style and size)
    try:
        font = ImageFont.truetype("certifciate\\marriage-font\\Roboto\\Roboto-Regular.ttf", 40)  # Use a ttf font (make sure it's installed)
    except IOError:
        font = ImageFont.load_default()  # Fallback if arial.ttf is not available

    # Add Place
    draw.text((1439, 561), f"{sign_of_consent.place}" , font=font, fill="#37363a")

    # current date 
    draw.text((1439, 643), f"{today}" , font=font, fill="#37363a")

    # Add To father name
    draw.text((207, 721), f"{sign_of_consent.father_name}" , font=font, fill="#37363a")

    # add from father name
    draw.text((207, 787), f"Father Dominic" , font=font, fill="#37363a")

    # add bride or groom name
    draw.text((750, 1037), sign_of_consent.bride_or_groom_name , font=font, fill="#37363a")

    # Add house name
    draw.text((750, 1111), f"{sign_of_consent.house_name}" , font=font, fill="#37363a")

    # Add Baptism name
    draw.text((750, 1198), f"{sign_of_consent.baptism_name}" , font=font, fill="#37363a")

    # add parents name 
    draw.text((750, 1265), f"{sign_of_consent.father_parent_name}  -  {sign_of_consent.mother_parent_name}" , font=font, fill="#37363a")

    # add DOB
    draw.text((750, 1424), f"{sign_of_consent.date_of_birth}" , font=font, fill="#37363a")

    # baptism_date_place 
    draw.text((750, 1502), sign_of_consent.baptism_date_place , font=font, fill="#37363a")

    # Date of sign of consent
    draw.text((803, 1576), f"{sign_of_consent.date_of_proposed_consent}" , font=font, fill="#37363a")

    # Add vacancy
    draw.text((283, 1738), f"{sign_of_consent.vacancy_permission}" , font=font, fill="#37363a")

    
    # Save the updated certificate to a BytesIO object in memory
    img_io = BytesIO()
    img.save(img_io, format='PDF')
    img_io.seek(0)

    # Return the image as a downloadable response
    response = HttpResponse(img_io, content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="{sign_of_consent.bride_or_groom_name}-{sign_of_consent.date} sign of consent.pdf"'  # Force download with the filename
    return response

def generate_marriageadvertisement(request, ma_id):
    # Fetch the marriage data based on the ID
    marriageadvertisement = get_object_or_404(MarriageAdvertisement, id=ma_id)

    today = datetime.today().strftime('%d %B %y')

    # Path to your certificate template image
    certificate_image_path = "certifciate\\certificates\\idukki_rupatha_vivaha_parysyakuri.jpg"  # Update with actual path

    # Open the certificate template image
    img = Image.open(certificate_image_path)
    draw = ImageDraw.Draw(img)

    # Define font and size (you can adjust the font style and size)
    try:
        font = ImageFont.truetype("certifciate\\marriage-font\\Roboto\\Roboto-Regular.ttf", 40)  # Use a ttf font (make sure it's installed)
    except IOError:
        font = ImageFont.load_default()  # Fallback if arial.ttf is not available

    # Add Place
    draw.text((1439, 561), f"{marriageadvertisement.place}" , font=font, fill="#37363a")

    # current date 
    draw.text((1439, 643), f"{today}" , font=font, fill="#37363a")

    # Add To father name
    draw.text((207, 721), f"{marriageadvertisement.father_name}" , font=font, fill="#37363a")

    # add from father name
    draw.text((207, 787), f"Father Dominic" , font=font, fill="#37363a")

    # add bride or groom name
    draw.text((750, 1037), marriageadvertisement.bride_or_groom_name , font=font, fill="#37363a")

    # Add house name
    draw.text((750, 1111), f"{marriageadvertisement.house_name}" , font=font, fill="#37363a")

    # Add Baptism name
    draw.text((750, 1198), f"{marriageadvertisement.baptism_name}" , font=font, fill="#37363a")

    # add parents name 
    draw.text((750, 1265), f"{marriageadvertisement.father_parent_name}  -  {marriageadvertisement.mother_parent_name}" , font=font, fill="#37363a")

    # add DOB
    draw.text((750, 1424), f"{marriageadvertisement.date_of_birth}" , font=font, fill="#37363a")

    # baptism_date_place 
    draw.text((750, 1502), marriageadvertisement.baptism_date_place , font=font, fill="#37363a")

    # Date of sign of consent
    draw.text((803, 1576), f"{marriageadvertisement.date_of_proposed_consent}" , font=font, fill="#37363a")

    # Add vacancy
    draw.text((283, 1738), f"{marriageadvertisement.vacancy_permission}" , font=font, fill="#37363a")

    
    # Save the updated certificate to a BytesIO object in memory
    img_io = BytesIO()
    img.save(img_io, format='PDF')
    img_io.seek(0)

    # Return the image as a downloadable response
    response = HttpResponse(img_io, content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="{marriageadvertisement.bride_or_groom_name}-{marriageadvertisement.date} sign of consent.pdf"'  # Force download with the filename
    return response

def generate_kettu_kkuri(request, kk_id):
    # Fetch the marriage data based on the ID
    kettu_kuri = get_object_or_404(KettuKuri, id=kk_id)

    today = datetime.today().strftime('%d %B %y')

    # Path to your certificate template image
    certificate_image_path = "certifciate\\certificates\\idukki_rupatha_vivaha_deshakuri.jpg"  # Update with actual path

    # Open the certificate template image
    img = Image.open(certificate_image_path)
    draw = ImageDraw.Draw(img)

    # Define font and size (you can adjust the font style and size)
    try:
        font = ImageFont.truetype("certifciate\\marriage-font\\Roboto\\Roboto-Regular.ttf", 40)  # Use a ttf font (make sure it's installed)
    except IOError:
        font = ImageFont.load_default()  # Fallback if arial.ttf is not available

    # Add Place
    draw.text((1439, 561), f"{kettu_kuri.place}" , font=font, fill="#37363a")

    # current date 
    draw.text((1439, 643), f"{today}" , font=font, fill="#37363a")

    # Add To father name
    draw.text((207, 721), f"{kettu_kuri.father_name}" , font=font, fill="#37363a")

    # add from father name
    draw.text((207, 787), f"Father Dominic" , font=font, fill="#37363a")

    # add bride or groom name
    draw.text((750, 1037), kettu_kuri.bride_or_groom_name , font=font, fill="#37363a")

    # Add house name
    draw.text((750, 1111), f"{kettu_kuri.house_name}" , font=font, fill="#37363a")

    # Add Baptism name
    draw.text((750, 1198), f"{kettu_kuri.baptism_name}" , font=font, fill="#37363a")

    # add parents name 
    draw.text((750, 1265), f"{kettu_kuri.father_parent_name}  -  {kettu_kuri.mother_parent_name}" , font=font, fill="#37363a")

    # add DOB
    draw.text((750, 1424), f"{kettu_kuri.date_of_birth}" , font=font, fill="#37363a")

    # baptism_date_place 
    draw.text((750, 1502), kettu_kuri.baptism_date_place , font=font, fill="#37363a")

    # Date of sign of consent
    draw.text((803, 1576), f"{kettu_kuri.date_of_proposed_consent}" , font=font, fill="#37363a")

    # Add vacancy
    draw.text((283, 1738), f"{kettu_kuri.vacancy_permission}" , font=font, fill="#37363a")

    
    # Save the updated certificate to a BytesIO object in memory
    img_io = BytesIO()
    img.save(img_io, format='PDF')
    img_io.seek(0)

    # Return the image as a downloadable response
    response = HttpResponse(img_io, content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="{kettu_kuri.bride_or_groom_name}-{kettu_kuri.date} sign of consent.pdf"'  # Force download with the filename
    return response

def generate_marriage_certificate(request, marriage_id):
    # Fetch the marriage data based on the ID
    marriage = get_object_or_404(Marriage, id=marriage_id)

    today = datetime.today().strftime('%d %B %y')

    # Path to your certificate template image
    certificate_image_path = "certifciate\\certificates\\cerificate of marriage.jpg"  # Update with actual path

    # Open the certificate template image
    img = Image.open(certificate_image_path)
    draw = ImageDraw.Draw(img)

    # Define font and size (you can adjust the font style and size)
    try:
        mainfont = ImageFont.truetype("certifciate\\marriage-font\\date-achan-font\\KelvinchBold-9YpPZ.ttf", 70)  # Use a ttf font (make sure it's installed)
        idfont = ImageFont.truetype("certifciate\\marriage-font\\date-achan-font\\KelvinchBold-9YpPZ.ttf", 85)  # Use a ttf font (make sure it's installed)
    except IOError:
        font = ImageFont.load_default()  # Fallback if arial.ttf is not available

    # id 
    draw.text((366, 641), f"{marriage.krama_number}" , font=mainfont, fill="#343233")

    # Add Groom's Name (position it where you want on the image)
    draw.text((1603, 790), f"{marriage.groom_name}" , font=mainfont, fill="#343233")

    # Add geooms name's Name
    draw.text((1210, 905), f"{marriage.groom_name}" , font=mainfont, fill="#343233")

    # add groom father name 
    draw.text((564, 995), f"{marriage.groom_father_name}" , font=mainfont, fill="#343233")

    # add groom parish 
    draw.text((564, 1095), marriage.groom_parish_name , font=mainfont, fill="#343233")



    # Add Groom's Name (position it where you want on the image)
    draw.text((1101, 1184), f"{marriage.bride_name}" , font=mainfont, fill="#343233")

    # Add geooms name's Name
    draw.text((706, 1276), f"{marriage.bride_name}" , font=mainfont, fill="#343233")

    # add groom father name 
    draw.text((175, 1390), f"{marriage.bride_father_name}" , font=mainfont, fill="#343233")

    # add groom parish 
    draw.text((175, 1480), marriage.bride_parish_name , font=mainfont, fill="#343233")



    # blessed by 
    draw.text((1369, 1574), marriage.vaidh_name , font=mainfont, fill="#343233")

    # place of marriage 
    draw.text((678, 1665), marriage.marriage_place , font=mainfont, fill="#343233")

    # date of marriage 
    draw.text((678, 1767), f"{marriage.marriage_date}" , font=mainfont, fill="#343233")

    # date in letter 
    date_obj = datetime.strptime(str(marriage.marriage_date), "%Y-%m-%d")
    date_letters = date_obj.strftime('%d %B %y')

    draw.text((1587, 1767), f"{date_letters}" , font=mainfont, fill="#343233")

    # first witness
    draw.text((880, 2100), f"{marriage.first_witness_name} / {marriage.first_witness_house} / { marriage.first_witness_parish}" , font=mainfont, fill="#343233")

    # second witness
    draw.text((880, 2214), f"{marriage.second_witness_name} / {marriage.second_witness_house} / { marriage.second_witness_parish}" , font=mainfont, fill="#343233")

    # today date 
    draw.text((320, 2850), f"{today}" , font=mainfont, fill="#343233")

    
    # Save the updated certificate to a BytesIO object in memory
    img_io = BytesIO()
    img.save(img_io, format='PDF')
    img_io.seek(0)

    # Return the image as a downloadable response
    response = HttpResponse(img_io, content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="{marriage.groom_name}-{marriage.bride_name} marriage certificate.pdf"'  # Force download with the filename
    return response

def marriage_details(request,pk):
    if request.user.is_authenticated :
        marriage = Marriage.objects.get(id=pk)
        context = {
            "title":"Marriage Details Admin Page",
            "data":marriage,
        }
        return render(request, "admin_marriage_detail.html", context)
    else:
        return redirect(admin_login)

def marriage_certification(request):
    if request.user.is_authenticated :
        filter_search = request.GET.get('filter_search', '')
        # Fetch all marriages
        marriages = Marriage.objects.all()
        sign_0f_consent = SignOfConsent.objects.all()
        marriage_advertisement = MarriageAdvertisement.objects.all()
        kettukkuri = KettuKuri.objects.all()


        # Apply filter if there's any search query
        if filter_search:
            marriages = marriages.filter(
                Q(groom_name__icontains=filter_search) |
                Q(bride_name__icontains=filter_search) |
                Q(groom_parish_name__icontains=filter_search) |
                Q(bride_parish_name__icontains=filter_search) |
                Q(groom_father_name__icontains=filter_search) |
                Q(bride_father_name__icontains=filter_search) |
                Q(vaidh_name__icontains=filter_search) |
                Q(marriage_date__icontains=filter_search)
            )

        # Initially reverse the queryset (latest first by default)
        marriages = marriages.order_by('-id')

        # Apply dynamic sorting without reversing
        sort_by = request.GET.get('sort_by', '-krama_number')  # No default sorting for user-specified sort_by
        if sort_by:
            marriages = marriages.order_by(sort_by)

        context = {
            "title":"Marriage Table Admin Page",
            'data': marriages,
            'formA':sign_0f_consent,
            'formB':marriage_advertisement,
            'formC':kettukkuri,
            'filter_search': filter_search,
            'sort_by': sort_by,
        }

        return render(request, "admin_marriage_table.html", context)
    else:
        return redirect(admin_login)
    
def save_marriage_form(request):
    if request.method == "POST":
        # Groom details
        groom_parish = request.POST.get("groomparish", "")
        groom_parish_name = request.POST.get("other-parish-name") if groom_parish == "other" else request.POST.get("groom-parish-name", "")
        groom_unit = request.POST.get("other-parish-unit") if groom_parish == "other" else request.POST.get("groom-units", "")
        groom_house_name = request.POST.get("other-parish-house-name") if groom_parish == "other" else request.POST.get("groom-house", "")
        groom_house_id = request.POST.get("groom-house-id", "")
        groom_name = request.POST.get("other-parish-groom-name") if groom_parish == "other" else request.POST.get("groom-name", "")
        groom_father_name = request.POST.get("other-parish-groom-father-name") if groom_parish == "other" else request.POST.get("groom-father-name", "")
        groom_mother_name = request.POST.get("other-parish-groom-mother-name") if groom_parish == "other" else request.POST.get("groom-mother", "")
        groom_date_of_birth = request.POST.get("other-parish-groom-dateofbirth") if groom_parish == "other" else request.POST.get("groom_date_of_birth", "")
        groom_baptism_date = request.POST.get("other-parish-groom-baptismdate") if groom_parish == "other" else request.POST.get("groom-baptism-date", "")

        # Date conversion for grooming dates (just as an example)
        try:
            groom_date_of_birth = datetime.strptime(groom_date_of_birth, "%Y-%m-%d") if groom_date_of_birth else None
            groom_baptism_date = datetime.strptime(groom_baptism_date, "%Y-%m-%d") if groom_baptism_date else None
        except ValueError:
            groom_date_of_birth = None
            groom_baptism_date = None

        # Bride details
        bride_parish = request.POST.get("brideparish", "")
        bride_parish_name = request.POST.get("other-parish-name") if bride_parish == "other" else request.POST.get("bride-parish-name", "")
        bride_unit = request.POST.get("other-parish-unit") if bride_parish == "other" else request.POST.get("bride-units", "")
        bride_house_name = request.POST.get("other-parish-house-name") if bride_parish == "other" else request.POST.get("bride-house", "")
        bride_house_id = request.POST.get("bride-house-id", "")
        bride_name = request.POST.get("other-parish-bride-name") if bride_parish == "other" else request.POST.get("bride-name", "")
        bride_father_name = request.POST.get("other-parish-bride-father-name") if bride_parish == "other" else request.POST.get("bride-father-name", "")
        bride_mother_name = request.POST.get("other-parish-bride-mother-name") if bride_parish == "other" else request.POST.get("bride-mother", "")
        bride_date_of_birth = request.POST.get("other-parish-bride-dateofbirth") if bride_parish == "other" else request.POST.get("bride_date_of_birth", "")
        bride_baptism_date = request.POST.get("other-parish-bride-baptismdate") if bride_parish == "other" else request.POST.get("bride-baptism-date", "")

        # Date conversion for bride dates (just as an example)
        try:
            bride_date_of_birth = datetime.strptime(bride_date_of_birth, "%Y-%m-%d") if bride_date_of_birth else None
            bride_baptism_date = datetime.strptime(bride_baptism_date, "%Y-%m-%d") if bride_baptism_date else None
        except ValueError:
            bride_date_of_birth = None
            bride_baptism_date = None

        # Witnesses and other details
        first_witness_name = request.POST.get("first-witness-name", "")
        first_witness_house = request.POST.get("first-witness-house", "")
        first_witness_parish = request.POST.get("first-witness-parish", "")
        second_witness_name = request.POST.get("second-witness-name", "")
        second_witness_house = request.POST.get("second-witness-house", "")
        second_witness_parish = request.POST.get("second-witness-parish", "")
        marriage_date = request.POST.get("marriage-date", "")
        marriage_date_parsed = parse_date(marriage_date) if marriage_date else None
        marriage_place = request.POST.get("marriage-place", "")
        vaidh_name = request.POST.get("ashirvadicha-vaidh-name", "")
        remark = request.POST.get("remark", "")
        email = request.POST.get("Achan-email", "")

        # Save to the database
        Marriage.objects.create(
            groom_parish=groom_parish,
            groom_parish_name=groom_parish_name,
            groom_unit=groom_unit,
            groom_house_name=groom_house_name,
            groom_name=groom_name,
            groom_father_name=groom_father_name,
            groom_mother_name=groom_mother_name,
            groom_date_of_birth=groom_date_of_birth,
            groom_baptism_date=groom_baptism_date,
            bride_parish=bride_parish,
            bride_parish_name=bride_parish_name,
            bride_unit=bride_unit,
            bride_house_name=bride_house_name,
            bride_name=bride_name,
            bride_father_name=bride_father_name,
            bride_mother_name=bride_mother_name,
            bride_date_of_birth=bride_date_of_birth,
            bride_baptism_date=bride_baptism_date,
            first_witness_name=first_witness_name,
            first_witness_house=first_witness_house,
            first_witness_parish=first_witness_parish,
            second_witness_name=second_witness_name,
            second_witness_house=second_witness_house,
            second_witness_parish=second_witness_parish,
            marriage_date=marriage_date,
            marriage_place=marriage_place,
            vaidh_name=vaidh_name,
            remark=remark,
            email=email,
        )

        # Update HouseMember with marriage_date
        if groom_house_id and marriage_date_parsed:
            groom_member = HouseMember.objects.filter(house__id=groom_house_id, name=groom_name).first()
            if groom_member:
                groom_member.wedding_date = marriage_date_parsed
                groom_member.save()

        if bride_house_id and marriage_date_parsed:
            bride_member = HouseMember.objects.filter(house__id=bride_house_id, name=bride_name).first()
            if bride_member:
                bride_member.wedding_date = marriage_date_parsed
                bride_member.save()

        return JsonResponse({"success": True, "message": "Marriage form saved successfully."})
    
    return JsonResponse({"success": False, "message": "Invalid request method."})

def marriage(request):
    if request.user.is_authenticated :
        return render(request , 'admin_marriage_registration.html',{"title":"Marriage Registration Admin Page"})
    else:
        return redirect(admin_login)

def house(request):
    if request.user.is_authenticated :
        filter_name = request.GET.get('filter_name', '')
        
        sort_by = request.GET.get('sort_by', 'unit')  # Default sorting is by house name

        # Get all houses from the House model
        houses = House.objects.all()

        # Apply filters if they exist
        if filter_name:
            houses = houses.filter(
                                Q(unit__unit_name__icontains=filter_name) |
                                Q(house_name__icontains=filter_name) |
                                Q(father_name__icontains=filter_name)
                                )  # Filters house names containing the search term


        # Sorting options
        if sort_by == 'unit':
            houses = houses.order_by('unit')  # Sort by unit
        elif sort_by == 'house_name':
            houses = houses.order_by('house_name')  # Sort by house name (alphabetically)
        else:
            houses = houses.order_by('father_name')  # Sort by house owner name

        # Context for the template
        context = {
            "title":"Home Admin Page",
            'data': houses,
            'filter_name': filter_name,
            'sort_by': sort_by,
        }

        return render(request, 'admin_main.html', context)
    else:
        return redirect(admin_login)
    # Get filtering and sorting parameters from the GET request

def members(request,pk):
    if request.user.is_authenticated :
        # Get house owner details
        house_owner = House.objects.get(id=pk)

        # Get all members of the house
        data = HouseMember.objects.filter(house=pk)

        # inlaw details 
        nephews = nephew.objects.filter(Q(father_house__id=pk) | Q(mother_house__id=pk))


        context = {
            "title":"House Members Admin Page",
            "data":data,
            "house_owner":house_owner,
            "nephews":nephews,
        }

        return render(request, "admin_house_members.html", context) 
    else:
        return redirect(admin_login)

def apply_certificate(request):
    if request.user.is_authenticated :
        return render(request, "admin_apply_certificate.html",{"title":"Certificate Approval Admin Page",})
    else:
        return redirect(admin_login)

