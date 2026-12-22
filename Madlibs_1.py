print("Welcome to Madlibs!\n")
name=input("Enter a name: ")
place=input("Enter a place: ")
animal=input("Enter an animal: ")
thing=input("Enter an object: ")
adjective1=input("Enter an adjective(for the person): ")
adjective2=input("Enter an adjective(for the place): ")
adjective3=input("Enter an adjective(for the animal): ")
adjective4=input("Enter an adjective(for the object): ")
story= f"""
One day, a {adjective1} person called {name} decided to embark on a journey to {place}. {place} was a {adjective2} 
place, with {adjective3} {animal} seen around every corner. {place} was known especially for {thing} which was 
known to be {adjective4}.
"""
print(story)
