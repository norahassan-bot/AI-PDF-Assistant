import random
import itertools


LOCATIONS = ["A", "B", "C"]

DISTANCE_MATRIX = {

    ("A", "B"): 10,
    ("B", "A"): 10,

    ("A", "C"): 8,
    ("C", "A"): 8,

    ("B", "C"): 7,
    ("C", "B"): 7
}


def route_distance(route):

    total = 0

    for i in range(len(route) - 1):

        city1 = route[i]
        city2 = route[i + 1]

        total += DISTANCE_MATRIX[(city1, city2)]

    return total


ALL_ROUTES = list(
    itertools.permutations(LOCATIONS)
)

N_ROUTES = len(ALL_ROUTES)


def index_to_route(index):

    i = int(round(index)) % N_ROUTES\

    return list(ALL_ROUTES[i])


N_PARTICLES = 5
N_ITERATIONS = 10

W = 0.7
C1 = 1.5
C2 = 1.5

V_MAX = 3


particles = []

for _ in range(N_PARTICLES):

    position = random.uniform(0, N_ROUTES - 1)

    velocity = random.uniform(-V_MAX, V_MAX)

    route = index_to_route(position)

    distance = route_distance(route)

    particle = {

        "position": position,

        "velocity": velocity,

        "pbest_position": position,

        "pbest_distance": distance
    }

    particles.append(particle)


best_particle = min(
    particles,
    key=lambda p: p["pbest_distance"]
)

gbest_position = best_particle["pbest_position"]

gbest_distance = best_particle["pbest_distance"]



for iteration in range(N_ITERATIONS):

    print(f"\n========== ITERATION {iteration+1} ==========")

    for i, particle in enumerate(particles):


        current_route = index_to_route(
            particle["position"]
        )

        current_distance = route_distance(
            current_route
        )


        r1 = random.random()
        r2 = random.random()


        cognitive = (
            C1
            * r1
            * (
                particle["pbest_position"]
                - particle["position"]
            )
        )

        social = (
            C2
            * r2
            * (
                gbest_position
                - particle["position"]
            )
        )

        new_velocity = (
            W * particle["velocity"]
            + cognitive
            + social
        )

        new_velocity = max(
            -V_MAX,
            min(V_MAX, new_velocity)
        )

        particle["velocity"] = new_velocity

        
        particle["position"] = (
            particle["position"]
            + particle["velocity"]
        )

        particle["position"] = (
            particle["position"]
            % N_ROUTES
        )

        
        new_route = index_to_route(
            particle["position"]
        )

        new_distance = route_distance(
            new_route
        )

    
        if (
            new_distance
            < particle["pbest_distance"]
        ):

            particle["pbest_distance"] = (
                new_distance
            )

            particle["pbest_position"] = (
                particle["position"]
            )

        
        if (
            particle["pbest_distance"]
            < gbest_distance
        ):

            gbest_distance = (
                particle["pbest_distance"]
            )

            gbest_position = (
                particle["pbest_position"]
            )


        print(f"\nParticle {i+1}")

        print("Route:", new_route)

        print("Distance:", new_distance)

        print(
            "Velocity:",
            round(particle["velocity"], 2)
        )


best_route = index_to_route(
    gbest_position
)

print("\n==============================")

print("FINAL RESULT")

print("==============================")

print("Best Route:", best_route)

print("Minimum Distance:", gbest_distance)

