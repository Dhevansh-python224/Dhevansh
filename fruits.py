class Fruits:
    typefruit="berries"
    def __init__(self, colour, taste):
        self.colour=colour
        self.taste=taste

raspberries=Fruits('red', 'sweet')
print(f"raspberries taste like {raspberries.taste}.")
print(f"raspberries have a colour of {raspberries.colour}.")


strawberries=Fruits('red', 'sweet')
print(f"Strawberries taste like {strawberries.taste}.")
print(f"strawberries have a colour of {strawberries.colour}.")
 