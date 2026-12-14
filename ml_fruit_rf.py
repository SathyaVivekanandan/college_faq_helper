from collections import Counter
import random

train = [
    ((150, 7.0), "apple"), ((170, 7.4), "apple"), ((140, 6.8), "apple"),
    ((110, 4.0), "banana"), ((120, 3.8), "banana"), ((105, 4.2), "banana"),
]

def predict(item):
    random.seed(42)
    votes = []

    for _ in range(100):
        sample = random.choices(train, k=len(train))
        apples = [x for x in sample if x[1] == "apple"]
        bananas = [x for x in sample if x[1] == "banana"]

        apple_center = (
            sum(x[0][0] for x in apples) / len(apples),
            sum(x[0][1] for x in apples) / len(apples)
        ) if apples else (150, 7.0)

        banana_center = (
            sum(x[0][0] for x in bananas) / len(bananas),
            sum(x[0][1] for x in bananas) / len(bananas)
        ) if bananas else (110, 4.0)

        guess = min(
            [("apple", apple_center), ("banana", banana_center)],
            key=lambda x: ((x[1][0]-item[0])**2 +
                           (x[1][1]-item[1])**2)
        )[0]

        votes.append(guess)

    return Counter(votes).most_common(1)[0][0]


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