import random
import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.linear_model import SGDClassifier
from sklearn.metrics import accuracy_score

# Load dataset
data = load_iris()
X = data.data
y = data.target

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# PSO Parameters
num_particles = 5
iterations = 10

w = 0.5      # inertia
c1 = 1.5     # cognitive
c2 = 1.5     # social

# Initialize particles
particles = []
velocities = []

for _ in range(num_particles):
    # learning rate between 0.0001 and 1
    position = random.uniform(0.0001, 1)
    velocity = random.uniform(-0.1, 0.1)

    particles.append(position)
    velocities.append(velocity)

# Personal best
pbest_positions = particles.copy()
pbest_scores = []

# Fitness function
def fitness(learning_rate):
    model = SGDClassifier(
        loss="log_loss",
        learning_rate="constant",
        eta0=learning_rate,
        max_iter=1000,
        random_state=42
    )

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    return accuracy

# Evaluate initial particles
for p in particles:
    pbest_scores.append(fitness(p))

# Global best
gbest_index = np.argmax(pbest_scores)
gbest_position = pbest_positions[gbest_index]
gbest_score = pbest_scores[gbest_index]

# PSO Main Loop
for iteration in range(iterations):

    print(f"\nIteration {iteration + 1}")

    for i in range(num_particles):

        r1 = random.random()
        r2 = random.random()

        # Update velocity
        velocities[i] = (
            w * velocities[i]
            + c1 * r1 * (pbest_positions[i] - particles[i])
            + c2 * r2 * (gbest_position - particles[i])
        )

        # Update position
        particles[i] += velocities[i]

        # Keep value in range
        particles[i] = max(0.0001, min(particles[i], 1))

        # Calculate fitness
        score = fitness(particles[i])

        print(
            f"Particle {i+1} | LR = {particles[i]:.4f} | Accuracy = {score:.4f}"
        )

        # Update personal best
        if score > pbest_scores[i]:
            pbest_scores[i] = score
            pbest_positions[i] = particles[i]

        # Update global best
        if score > gbest_score:
            gbest_score = score
            gbest_position = particles[i]

# Final Result
print("\nBest Learning Rate:", gbest_position)
print("Best Accuracy:", gbest_score)