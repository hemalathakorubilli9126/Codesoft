movies = {
    "action": ["KGF", "Pushpa", "Salaar"],
    "comedy": ["Jathi Ratnalu", "F2", "MAD"],
    "drama": ["Hi Nanna", "Sita Ramam", "Lucky Baskhar"]
}

genre = input("Enter genre (action/comedy/drama): ").lower()

if genre in movies:
    print("Recommended Movies:")
    for movie in movies[genre]:
        print("-", movie)
else:
    print("Genre not found")