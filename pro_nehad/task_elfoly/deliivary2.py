import random
import math
import itertools

# ─────────────────────────────────────────────
# 1. Distance Matrix  (symmetric, in km)
# ─────────────────────────────────────────────
LOCATIONS = ["A", "B", "C"]

DISTANCE_MATRIX = {
    ("A", "B"): 10, ("B", "A"): 10,
    ("A", "C"): 8,  ("C", "A"): 8,
    ("B", "C"): 7,  ("C", "B"): 7,
    ("A", "A"): 0,  ("B", "B"): 0, ("C", "C"): 0,
}

def route_distance(route: list[str]) -> float:
    """Calculate the total distance of a route (list of location names)."""
    return sum(DISTANCE_MATRIX[(route[i], route[i + 1])]
               for i in range(len(route) - 1))


# ─────────────────────────────────────────────
# 2. Route Encoding
#    A route is encoded as a permutation index
#    (integer) so PSO can work in continuous space.
# ─────────────────────────────────────────────
ALL_ROUTES = list(itertools.permutations(LOCATIONS))   # 6 permutations
N_ROUTES   = len(ALL_ROUTES)                           # 6

def index_to_route(idx: float) -> list[str]:
    """Map a continuous position → nearest valid route."""
    i = int(round(idx)) % N_ROUTES
    return list(ALL_ROUTES[i])


# ─────────────────────────────────────────────
# 3. PSO Parameters
# ─────────────────────────────────────────────
N_PARTICLES  = 10      # swarm size
N_ITERATIONS = 20      # number of generations
W  = 0.7               # inertia weight
C1 = 1.5               # cognitive coefficient (personal best)
C2 = 1.5               # social coefficient   (global best)
V_MAX = N_ROUTES / 2   # velocity clamp


# ─────────────────────────────────────────────
# 4. Particle Class
# ─────────────────────────────────────────────
class Particle:
    def __init__(self):
        self.position  = random.uniform(0, N_ROUTES - 1)   # x(i)
        self.velocity  = random.uniform(-V_MAX, V_MAX)     # v(i)

        self.pbest_pos  = self.position
        self.pbest_dist = route_distance(index_to_route(self.position))

    @property
    def current_route(self) -> list[str]:
        return index_to_route(self.position)

    @property
    def current_distance(self) -> float:
        return route_distance(self.current_route)

    # ── Velocity Update ──────────────────────────────────────────────
    # v(i)(t+1) = w·v(i)(t)  +  c1·r1·(pBest - x(i)(t))
    #                         +  c2·r2·(gBest - x(i)(t))
    def update_velocity(self, gbest_pos: float):
        r1 = random.random()
        r2 = random.random()

        cognitive = C1 * r1 * (self.pbest_pos - self.position)
        social    = C2 * r2 * (gbest_pos      - self.position)

        self.velocity = W * self.velocity + cognitive + social
        # Clamp velocity
        self.velocity = max(-V_MAX, min(V_MAX, self.velocity))

    # ── Position Update ──────────────────────────────────────────────
    # x(i)(t+1) = x(i)(t) + v(i)(t+1)
    def update_position(self):
        self.position = self.position + self.velocity
        # Keep within valid index range
        self.position = self.position % N_ROUTES

    # ── Update Personal Best ─────────────────────────────────────────
    def update_pbest(self):
        dist = self.current_distance
        if dist < self.pbest_dist:
            self.pbest_dist = dist
            self.pbest_pos  = self.position


# ─────────────────────────────────────────────
# 5. PSO Main Loop
# ─────────────────────────────────────────────
def run_pso():
    print("=" * 60)
    print("  PSO – Delivery Route Optimization")
    print("=" * 60)
    print(f"\nLocations : {LOCATIONS}")
    print(f"Particles : {N_PARTICLES}  |  Iterations : {N_ITERATIONS}")
    print(f"w={W}  c1={C1}  c2={C2}\n")

    # ── Initialization ───────────────────────────────────────────────
    swarm = [Particle() for _ in range(N_PARTICLES)]

    # Global best
    gbest_particle = min(swarm, key=lambda p: p.pbest_dist)
    gbest_pos      = gbest_particle.pbest_pos
    gbest_dist     = gbest_particle.pbest_dist
    gbest_route    = index_to_route(gbest_pos)

    print("── Generation 1 (Initialization) ──────────────────────")
    for idx, p in enumerate(swarm[:3], 1):   # show first 3 like the problem
        print(f"  P{idx}: {' → '.join(p.current_route)}  |  {p.current_distance} km")
    print()

    # ── Iteration Loop ───────────────────────────────────────────────
    for iteration in range(1, N_ITERATIONS + 1):
        for particle in swarm:
            particle.update_velocity(gbest_pos)
            particle.update_position()
            particle.update_pbest()

            # Update global best
            if particle.pbest_dist < gbest_dist:
                gbest_dist  = particle.pbest_dist
                gbest_pos   = particle.pbest_pos
                gbest_route = index_to_route(gbest_pos)

        if iteration == 2:
            print("── Generation 2 Results ────────────────────────────────")
            for idx, p in enumerate(swarm[:3], 1):
                print(f"  P{idx}: {' → '.join(p.current_route)}  |  {p.current_distance} km")
            best_p = min(swarm[:3], key=lambda p: p.current_distance)
            bi = swarm[:3].index(best_p) + 1
            print(f"  Best in Generation 2 → P{bi} ({best_p.current_distance} km)\n")

        if iteration % 5 == 0 or iteration == N_ITERATIONS:
            print(f"  Iter {iteration:>3}: gBest = {' → '.join(gbest_route)}"
                  f"  |  {gbest_dist} km")

    # ── Final Results ────────────────────────────────────────────────
    print()
    print("=" * 60)
    print("  FINAL RESULT")
    print("=" * 60)
    print(f"  Optimal Route   : {' → '.join(gbest_route)}")
    print(f"  Minimum Distance: {gbest_dist} km")

    FUEL_RATE = 0.08   # litres per km  (example)
    fuel = gbest_dist * FUEL_RATE
    print(f"  Fuel Consumed   : {fuel:.2f} litres  (at {FUEL_RATE} L/km)")
    print()
    print("  ✔  PSO successfully found the shortest delivery route!")
    print("=" * 60)

    return gbest_route, gbest_dist


# ─────────────────────────────────────────────
# 6. Run
# ─────────────────────────────────────────────
if __name__ == "__main__":
    random.seed(42)   # reproducible results
    run_pso()