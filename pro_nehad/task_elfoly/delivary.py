import random

# ==========================================
# Delivery Routes (Particles)
# ==========================================

particles = [
    {
        "route": ["A", "B", "C"],
        "distance": 25
    },

    {
        "route": ["A", "C", "B"],
        "distance": 18
    },

    {
        "route": ["B", "A", "C"],
        "distance": 22
    }
]

# ==========================================
# PSO Parameters
# ==========================================

w = 0.7
c1 = 1.5
c2 = 1.5

# ==========================================
# Initialize Velocity
# ==========================================

for particle in particles:

    particle["velocity"] = random.uniform(-2, 2)

    # Personal Best
    particle["pbest_route"] = particle["route"]
    particle["pbest_distance"] = particle["distance"]

# ==========================================
# Find Global Best
# ==========================================

gbest = min(
    particles,
    key=lambda p: p["distance"]
)

gbest_route = gbest["route"]
gbest_distance = gbest["distance"]

# ==========================================
# Print Initial State
# ==========================================

print("========== INITIAL STATE ==========\n")

for i, p in enumerate(particles):

    print(f"P{i+1}")

    print("Route:", p["route"])

    print("Distance:", p["distance"])

    print("Velocity:", round(p["velocity"], 2))

    print("-" * 40)

print("\nGlobal Best Route:", gbest_route)

print("Global Best Distance:", gbest_distance)

# ==========================================
# PSO Iterations
# ==========================================

for iteration in range(5):

    print(f"\n========== ITERATION {iteration+1} ==========\n")

    for i, particle in enumerate(particles):

        # ----------------------------------
        # Random numbers
        # ----------------------------------

        r1 = random.random()
        r2 = random.random()

        # ----------------------------------
        # Velocity Update
        # ----------------------------------

        current_velocity = particle["velocity"]

        pbest_term = (
            particle["pbest_distance"]
            - particle["distance"]
        )

        gbest_term = (
            gbest_distance
            - particle["distance"]
        )

        new_velocity = (
            w * current_velocity
            + c1 * r1 * pbest_term
            + c2 * r2 * gbest_term
        )

        particle["velocity"] = new_velocity

        # ----------------------------------
        # Position Update
        # ----------------------------------

        # Simulate route improvement
        new_distance = (
            particle["distance"]
            - abs(new_velocity)
        )

        # Keep distance positive
        new_distance = max(new_distance, 1)

        particle["distance"] = round(
            new_distance,
            2
        )

        # ----------------------------------
        # Update pBest
        # ----------------------------------

        if (
            particle["distance"]
            < particle["pbest_distance"]
        ):

            particle["pbest_distance"] = (
                particle["distance"]
            )

            particle["pbest_route"] = (
                particle["route"]
            )

        # ----------------------------------
        # Print Particle Info
        # ----------------------------------

        print(f"P{i+1}")

        print("Route:", particle["route"])

        print(
            "Updated Distance:",
            particle["distance"],
            "km"
        )

        print(
            "Velocity:",
            round(particle["velocity"], 2)
        )

        print("-" * 40)

    # ======================================
    # Update Global Best
    # ======================================

    best_particle = min(
        particles,
        key=lambda p: p["pbest_distance"]
    )

    if (
        best_particle["pbest_distance"]
        < gbest_distance
    ):

        gbest_distance = (
            best_particle["pbest_distance"]
        )

        gbest_route = (
            best_particle["pbest_route"]
        )

# ==========================================
# Final Result
# ==========================================

print("\n========== FINAL RESULT ==========\n")

print("Best Route:", gbest_route)

print("Minimum Distance:", gbest_distance, "km")