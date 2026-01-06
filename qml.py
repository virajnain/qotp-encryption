#Quantum k-means clustering

import numpy as np
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.compiler import transpile

sim = AerSimulator()

def encode(qc, x):
    for i, bit in enumerate(x):
        qc.ry(np.pi * bit, i)

def quantum_similarity(x, y, shots=1024):
    qc = QuantumCircuit(len(x), len(x))

    encode(qc, x)
    qc.barrier()
    encode(qc, y)
    qc.barrier()

    # undo y
    for i, bit in enumerate(y):
        qc.ry(-np.pi * bit, i)

    qc.measure(range(len(x)), range(len(x)))

    compiled = transpile(qc, sim)
    result = sim.run(compiled, shots=shots).result()
    counts = result.get_counts()

    return counts.get("0" * len(x), 0) / shots

def assign_clusters(X, centroids):
    clusters = []
    for x in X:
        sims = [quantum_similarity(x, c) for c in centroids]
        clusters.append(np.argmax(sims))
    return clusters

def update_centroids(X, clusters, centroids):
    new_centroids = []

    for i, old_c in enumerate(centroids):
        points = [x for x, c in zip(X, clusters) if c == i]

        if len(points) == 0:
            # Empty cluster → keep old centroid
            new_centroids.append(old_c)
        else:
            new_centroids.append(
                np.round(np.mean(points, axis=0)).astype(int)
            )

    return new_centroids

def main():
    X = [
        [0,0,0,0],
        [0,0,1,1],
        [1,1,0,0],
        [1,1,1,1],
    ]

    k = 2
    centroids = [
        [0,0,0,0],
        [1,1,1,1],
    ]

    print("Starting quantum k-means...\n")

    for step in range(3):
        clusters = assign_clusters(X, centroids)
        centroids = update_centroids(X, clusters, centroids)

        print(f"Iteration {step}")
        print("Clusters:", clusters)
        print("Centroids:", centroids)
        print("-" * 30)

if __name__ == "__main__":
    main()
