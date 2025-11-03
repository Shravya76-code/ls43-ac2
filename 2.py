fruits = {
    "Apple": "Red",
    "Banana": "yellow",
    "grapes": "green",
    "orange": "orange",
    "blueberry": "blue"
}

print("original Dictionary:", fruits)

print("Color of Apple:", fruits["Apple"])

fruits["Mango"] = "Yellow"
print("After adding Mango:", fruits)

del fruits["orange"]
print("After removing orange:", fruits)

fruits["Grapes"] = "Purple"
print("After updating grapes color:", fruits)

print("All Keys:", fruits.keys())
print("All Values:", fruits.values())

print("Total items in dictionary:", len(fruits))