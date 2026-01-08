print("hello! i am ai whats your name")


name=input()
print(f"nice to meet you,{name}!")

print("how are you feeling today? (good/bad) :")
mood=input().lower()

if mood=='good':
    print("i am glad to hear that!")
elif mood=='bad':
    print("im sorry to hear that hope it gets better")
else:
    print(" i see sometimes its hard to put feelings into words") 


print("it was nice chatting with you,{name}. goodbye!")           