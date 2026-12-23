train = [
    ((150, 7.0), "apple"), ((170, 7.4), "apple"), ((140, 6.8), "apple"),
    ((110, 4.0), "banana"), ((120, 3.8), "banana"), ((105, 4.2), "banana"),
]

def predict(item):
    if item[0] > 130:
        return "apple"
    else:
        return "banana"

test = [
    ((160, 7.2), "apple"),
    ((115, 3.9), "banana"),
    ((135, 4.1), "banana")
]

correct = 0

for features, real in test:
    guess = predict(features)
    correct += guess == real
    print(features, "guess:", guess, "| real:", real)

accuracy = correct / len(test) * 100

print("Score:", correct, "of", len(test))
print("Accuracy:", accuracy, "%")