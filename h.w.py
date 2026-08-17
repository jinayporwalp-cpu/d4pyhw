#--------point scored by 4 teams-----------
teama = 50 
teamb = 70
teamc = 30
teamd = 90

#total of all team points
total = teama + teamb + teamc + teamd
percentage = total / 4
print("total of all 4 team :",total)
print("total percentage of all 4 teams :",percentage)

#----------to know the points and percentage of team a----------------
a = total - teama
percentage = a / 4
print("the total points scored by team a :",a)
print("the percentage of team a ",percentage)

#----------to know the points and percentage of team b----------------
b = total - teamb
percentage = b / 4
print("the total points scored by team b :",b)
print("the percentage of team b ",percentage)

#----------to know the points and percentage of team c----------------
c = total - teamc
percentage = c / 4
print("the total points scored by team c :",c)
print("the percentage of team c ",percentage)

#----------to know the points and percentage of team d----------------
d = total - teamd
percentage = d / 4
print("the total points scored by team d :",d)
print("the percentage of team d ",percentage)