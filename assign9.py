me = ["Superman", "Spiderman", "Titanic", "John Wick",
    "Interstellar", "The Matrix", "Black Panther", "Joker"]

first_friend = ["Superman", "Spiderman", "Titanic", "The Batman",
    "Interstellar", "Top Gun", "Black Panther", "Avengers"]

second_friend = ["Superman", "Spiderman", "Titanic", "John Wick",
    "Interstellar", "Thor", "Black Panther", "The Lion King"]
me = set(me)
first_friend = set(first_friend)
second_friend = set(second_friend)
all_three = me & first_friend & second_friend
print("Movies all three agree on:")
print(all_three)
only_me = me - first_friend - second_friend
print("Movies only I want:")
print(only_me)
me_friend1 = (me & first_friend) - second_friend
print("Only Me and Friend 1:")
print(me_friend1)
me_friend2 = (me & second_friend) - first_friend
print("Only Me and Friend 2:")
print(me_friend2)
friend1_friend2 = (first_friend & second_friend) - me
print("Only Friend 1 and Friend 2:")
print(friend1_friend2)
all_movies = me | first_friend | second_friend
print("All movies:")
print(all_movies)
movie_scores = {}
for movie in all_movies:
    score = 0

    if movie in me:
        score += 1

    if movie in first_friend:
        score += 1

    if movie in second_friend:
        score += 1

    movie_scores[movie] = score
    ranked_movies = sorted(
    movie_scores.items(),
    key=lambda x: x[1],
    reverse=True)

print("Compromise Ranking:")
for movie, score in ranked_movies:
    print(f"{movie}: {score} votes")