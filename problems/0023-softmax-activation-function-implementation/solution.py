import math

def softmax(scores: list[float]) -> list[float]:
    # Your code here
    max_scores = max(scores)

    exps = [math.exp(y-max_scores) for y in scores]
    total_sum = sum(exps)

    return [val/total_sum for val in exps]