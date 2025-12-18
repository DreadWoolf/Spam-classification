import numpy as np

def friedman_flach(ranks):
    # N :number of datasets.
    # k: number of algorithms
    N = len(ranks)
    k = len(ranks[0])

    # Overall mean rank (always (k+1)/2)
    R = (k + 1) / 2

    # Average rank for each algorithm
    avg_ranks = []
    for j in range(k):
        avg_ranks.append(sum(ranks[i][j] for i in range(N)) / N)

    # Numerator: N * sum_j (R_j - R)^2
    numerator = N * sum((avg_ranks[j] - R)**2 for j in range(k))

    # Denominator: (1 / (N*(k-1))) * sum_ij (R_ij - R)^2
    denominator = (1 / (N * (k - 1))) * sum(
        (ranks[i][j] - R)**2 for i in range(N) for j in range(k)
    )

    F = numerator / denominator
    return F, avg_ranks


def Nemenyi(avg_ranks, algorithm_names:list, N):

    # From the course literature (flach), then q_alpaha is 2.343 if k=3 & alpha is 0.05.
    q_alpha = 2.343

    # N: number of datasets.
    # k: number of algorithms.
    k = len(avg_ranks)

    CD = q_alpha * np.sqrt(k*(k+1)/(6*N))

    for i in range(k):
        for j in range(i+1, k):
            difference = abs(avg_ranks[i] - avg_ranks[j])
            if difference > CD:
                result = "Significant"
            else:
                result = "Not significant"
            print(f"Algorithm {algorithm_names[i]} vs {algorithm_names[j]}: |{difference:.4f}| are {result}")

    return CD

