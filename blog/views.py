from django.http import HttpResponse
def blog_list(request):
    return HttpResponse("All Blog Posts")
def blog_year(request, year):
    return HttpResponse(f"Year: {year}")
def blog_month(request, year, month):
    return HttpResponse(f"Year: {year}, Month: {month}")
def blog_detail(request, slug):
    return HttpResponse(f"Blog Slug: {slug}")