import pandas as pd
import numpy as np 

# List of possible names
names = ["James", "Jim", "Jimmy", "Jack", "Jackson", "William", "Will", "Billy", "Liam", "Noah", "Tom", "Tommy", "Thomas", "Henry", "Harry", "Lucas", "Luke", "Oliver", "Ollie", "Charlie", "Charles", "Leo", "Ethan", "Mason", "Alex", "Alexander", "Ben", "Benjamin", "Sam", "Sammy", "Samuel", "Max", "Daniel", "Dan", "Danny", "Harrison", "Harry", "Cooper", "Oscar", "Jacob", "Jake", "Lachlan", "Lachie", "Ryan", "Isaac", "Josh", "Joshua", "Ed", "Eddie", "Edward", "Xavier", "Huddo", "Hudson", "Hunter", "Seb", "Sebastian", "Eli", "Elijah", "Levi", "Paddy", "Patrick", "Dylan", "Nate", "Nathan", "Matt", "Matthew", "Mick", "Michael", "Joe", "Joey", "Joseph", "Dave", "David", "Andy", "Andrew", "Nick", "Nicholas", "Chris", "Christopher", "Jon", "Jonathan", "Adam", "Luke", "Cam", "Cameron", "Connor", "Mitch", "Mitchell", "Tyler", "Aaron", "Blake", "Callum", "Cal", "Riley", "Jordan", "Jordy", "Hamish", "Angus", "Flynn", "Darcy", "Corey", "Joel", "Scott", "Shaun", "Brendan", "Brodie", "Dean", "Marcus", "Simon", "Tim", "Timothy", "Paul", "Peter", "Mark", "Jason", "Toby", "Hayden", "Aiden", "Caleb", "Archie", "George", "Finn", "Beau", "Rhys", "Bailey", "Cody", "Trent", "Shane", "Troy", "Kieran", "Elliot", "Dom", "Dominic"]
hobbies = ["Hiking", "Gym", "Running", "Yoga", "Swimming", "Cycling", "Photography", "Travel", "Cooking", "Baking", "Reading", "Movies", "TV shows", "Gaming", "Board games", "Live music", "Playing guitar", "Playing piano", "Art", "Drawing", "Painting", "Dancing", "Camping", "Beach trips", "Coffee culture", "Wine tasting", "Foodie adventures", "Sports", "Gardening", "Podcasts"]

# Import attribute table from FrogID csv
attributeTable = pd.read_csv('FrogID6_final_dataset.csv')
N = len(attributeTable)

# Import image data from csv
profilePics = pd.read_csv("profilePics.csv")

# If an age is less than 18, reroll
ages = []
for i in range(N):
    age = int(np.random.normal(loc=24,scale=6))
    while age < 18:
        age = int(np.random.normal(loc=24,scale=6))
    ages.append(age) 

orientationWeights = [np.random.rand() for _ in range(N)]
lookingForWeights = [np.random.rand() for _ in range(N)]

# Insert randomly generated data into the attribute table
attributeTable["age"]=ages
attributeTable["name"]=[names[np.random.randint(100)] for _ in range(N)]
attributeTable["hobby1"]=[hobbies[np.random.randint(30)] for _ in range(N)]
attributeTable["hobby2"]=[hobbies[np.random.randint(30)] for _ in range(N)]
attributeTable["hobby3"]=[hobbies[np.random.randint(30)] for _ in range(N)]
attributeTable["orientation"]=["Straight" if orientationWeights[i] < 0.7 else ("Gay" if orientationWeights[i] < 0.85 else "Bisexual") for i in range(N)]
attributeTable["lookingFor"]=["Long-term relationship" if lookingForWeights[i] < 0.45 else "Casual fun" if orientationWeights[i] < 0.9 else "Just friends" for i in range(N)]

# Insert images and image credit into attribute table
picList = []
creditList = []
for i in range(N):
    scientificName = attributeTable.iloc[i]["scientificName"]
    possiblePics = profilePics.iloc[0][scientificName]
    picNumber = np.random.randint(possiblePics)+1
    picURL = profilePics.iloc[picNumber][scientificName]
    picCredit = profilePics.iloc[picNumber+8][scientificName]
    picList.append(picURL)
    creditList.append(picCredit)
attributeTable["profilePic"]=picList
attributeTable["picCredit"]=creditList




# Add common names to attribute table
#commonNames = pd.read_csv("FrogID_Common_Names.csv")
#attributeTable = pd.merge(attributeTable,commonNames,on="scientificName")

attributeTable.to_csv("FrogID6_final_dataset.csv",index=False)