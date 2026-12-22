animal_movies = ('The Lion King', 'Jurassic Park', 'Finding Nemo')

# Write your code here
t=list(animal_movies)
t.append("Dumbo")
t.append("Zootopia")
animal_movies=tuple(t)

print("Updated animal movies:", animal_movies)