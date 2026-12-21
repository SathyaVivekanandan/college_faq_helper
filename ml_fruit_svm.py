import math

train = [
    ((150, 7.0), "apple"), ((170, 7.4), "apple"), ((140, 6.8), "apple"),
    ((110, 4.0), "banana"), ((120, 3.8), "banana"), ((105, 4.2), "banana"),
]

def predict(item):
    apple = [x[0] for x in train if x[1] == "apple"]
    banana = [x[0] for x in train if x[1] == "banana"]

    a = (sum(x[0] for x in apple)/len(apple),
         sum(x[1] for x in apple)/len(apple))

    b = (sum(x[0] for x in banana)/len(banana),
         sum(x[1] for x in banana)/len(banana))

    return "apple" if math.dist(item, a) < math.dist(item, b) else "banana"

test = [
    ((160, 7.2), "apple"),
    ((115, 3.9), "banana"),
    ((130, 4.5), "banana")
]

correct = 0
for features, real in test:
    guess = predict(features)
    correct += guess == real
    print(features, "guess:", guess, "| real:", real)

print("Score:", correct, "of", len(test))
print("Accuracy:", correct / len(test) * 100, "%")