from django.shortcuts import render
from data_import.models import Restaurant, Booking, Supplier
from django.http import HttpResponse
import csv



# Create your views here.
def index(request):
    restaurants = Restaurant.objects.all()
    bookings = Booking.objects.all()
    suppliers = Supplier.objects.all()
    context = {
        "values": request.GET,
        "restaurants": restaurants,
        "bookings" : bookings,
        "suppliers" : suppliers,
    }
    return render(request,"pages/index.html",context)

def result(request):
    restaurants = Restaurant.objects.all()
    bookings = Booking.objects.all()
    suppliers = Supplier.objects.all()
    context = {
        "values": request.GET,
        "restaurants": restaurants,
        "bookings": bookings,
        "suppliers": suppliers,
    }
    return render(request, "pages/result.html", context)


def delete_restaurants(request):
    Restaurant.objects.all().delete()
    result = "restaurants data deleted successfully"
    context = {"result": result}
    return render(request, "pages/result.html",context)

def delete_bookings(request):
    Booking.objects.all().delete()
    result = "bookings data deleted successfully"
    context = {"result": result}
    return render(request, "pages/result.html",context)

def delete_suppliers(request):
    Supplier.objects.all().delete()
    result = "suppliers data deleted successfully"
    context = {"result": result}
    return render(request, "pages/result.html",context) 

def import_restaurants(request):
    Restaurant.objects.all().delete()

    try:
        inputfile = request.GET['inputfile']
        #if not inputfile:
        #    return render(request, "pages/index.html")
        with open(inputfile, "r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                obj, created = Restaurant.objects.get_or_create(
                    name=row['name'], 
                    defaults={
                    'cuisine' :row['cuisine'],
                    'address' :row['address'],
                    'phone' :row['phone']
                    }
                )
        result = "Operation finished"
    except FileNotFoundError:
        result = "{inputfile} not found"
    except KeyError as e:
        result = "CSV file format error"
    context = {"result": result}
    return render(request, "pages/result.html",context)

def import_bookings(request):
    Booking.objects.all().delete()
    try:
        inputfile = request.GET['inputfile']
        #if not inputfile:
        #    return render(request, "pages/index.html")
        with open(inputfile, 'r', newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                obj, created = Booking.objects.get_or_create(
                    cust_name=row['cust_name'],
                    defaults={
                        'phone': row['phone'],
                        'datetime': row['datetime'],
                        'num_persons': row['num_persons']
                    }
                )
        result = "Operation finished"
    except FileNotFoundError:
        result = "{inputfile} not found"
    except KeyError as e:
        result = "CSV file format error"
    context = {"result": result}
    return render(request, "pages/result.html",context)

def import_suppliers(request):
    Supplier.objects.all().delete()
    try:
        inputfile = request.GET["inputfile"]
  
        with open(inputfile, "r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                obj, created = Supplier.objects.get_or_create(
                    name=row["name"],
                    defaults={
                        "category": row["category"],
                        "leadtime": row["leadtime"],
                        "phone": row["phone"]
                    },
                )
        result = "Operation finished"
    except FileNotFoundError:
        result = "{inputfile} not found"
    except KeyError as e:
        result = "CSV file format error"
    context = {"result": result}
    return render(request, "pages/result.html", context)

def export_restaurants(request):
    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = 'attachment; filename="exported_restaurants.csv"'
    writer = csv.writer(response)
    writer.writerow(["name", "cuisine", "address", "phone"])
    for p in Restaurant.objects.all():
        writer.writerow([p.name, p.cuisine, p.address, p.phone])
    return response

def export_bookings(request):
    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = 'attachment; filename="exported_bookings.csv"'
    writer = csv.writer(response)
    writer.writerow(["cust_name", "phone", "datetime", "num_persons"])
    for c in Booking.objects.all():
        writer.writerow([c.cust_name, c.phone, c.datetime, c.num_persons])
    return response

def export_suppliers(request):
    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = 'attachment; filename="exported_suppliers.csv"'
    writer = csv.writer(response)
    writer.writerow(["name", "category", "leadtime", "phone"])
    for t in Supplier.objects.all():
        writer.writerow([t.name, t.category, t.leadtime, t.phone])
    return response