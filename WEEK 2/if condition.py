#"IF CONDITION"

#let us consider 'avengers movie'.This is 13+ movie.

print('please enter your birth year:')
birth_year=int(input())

current_year=2024

age=current_year-birth_year
if(age<13):
    print('you are under age,you cannot watch movie!')
else:
    print('you can watch movie,enjoy!')
print('have a nice day')