from django.shortcuts import render
from dashboard.models import BusinessListing
from django.core.paginator import Paginator

# Create your views here.

def home(request):
    approved_listings = BusinessListing.objects.filter(
        status="approved"
    ).order_by("-created_at")

    featured_listings = approved_listings[:4]

    featured_ids = list(featured_listings.values_list("id", flat=True))

    return render(request, "frontend/index.html", {
        "featured_listings": featured_listings,
        "featured_ids": featured_ids
    })


def vendors_page(request):

    approved_listings = BusinessListing.objects.filter(status="approved").order_by("-created_at")
    print("\n===== ALL BUSINESS TYPES =====")

    for item in BusinessListing.objects.all():
        print(
            item.business_name,
            "| Campus =", item.campus,
            "| Type =", item.business_type
        )
    # GET FILTER VALUES
    campus = request.GET.get("campus")
    business_type = request.GET.get("business_type")

    # APPLY FILTERS IF THEY EXIST
    if campus and campus != "all":
        approved_listings = approved_listings.filter(campus=campus)

    if business_type and business_type != "all":
        approved_listings = approved_listings.filter(business_type=business_type)

    # PAGINATION
    paginator = Paginator(approved_listings, 12)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    print("Campus =", campus)
    print("Business Type =", business_type)
    print("Results Found =", approved_listings.count())  # ADD THIS

    return render(request, "frontend/vendors.html", {
        "page_obj": page_obj,
        "campus": campus,
        "business_type": business_type
    })