from django.shortcuts import render, redirect
from .models import Movie

def home(request):
    movies = Movie.objects.all()
    return render(request, "booking/home.html", {"movies": movies})


def book_ticket(request, movie_id):
    movie = Movie.objects.get(id=movie_id)

    if request.method == "POST":
        count = int(request.POST.get("count"))

        if count <= movie.available_tickets:
            movie.available_tickets -= count
            movie.save()
            total = count * movie.price

            return render(request, "booking/book.html", {
                "movie": movie,
                "count": count,
                "total": total
            })

    return redirect("home")