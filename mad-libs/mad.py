place=input("Enter any Place: ")
weather=input("Just type any Weather: ")
animal=input("Name any Animal: ")
name=input("Enter a Name: ")
verb=input("Enter any Verb: ")

print("----------------------------------------------------")
print("Once upon a time....")
story_template = f"""In {weather} weather at {place}, {name} suddenly decided to {verb} a completely innocent {animal}.
No one knows why. Not even {name}.
The {animal} strongly disagreed with this life choice.
Things escalated quickly.
Witnesses still refuse to discuss what happened at {place} that day.
Since then, {name} avoids {animal}s whenever the weather turns {weather}."""

print(story_template.format(weather=weather, place=place,name=name,verb=verb,animal=animal))