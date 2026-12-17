"""Knowledge-based laptop recommender (standard library only)."""

# ---- Student details (edit these three lines) ----
STUDENT_NAME = "Roya Hany Saad"
STUDENT_ID = "220250022"
DOCKER_USER = "Roya_Hany"

# ---- Catalog: (id, name, price USD, RAM GB, storage GB, weight kg, type) ----
CATALOG = [
    (1, "Laptop A", 500, 8, 256, 1.5, "Office"),
    (2, "Laptop B", 800, 16, 512, 2.0, "Gaming"),
    (3, "Laptop C", 1200, 32, 1024, 2.5, "Gaming"),
    (4, "Laptop D", 650, 16, 512, 1.3, "Office"),
    (5, "Laptop E", 400, 8, 128, 1.8, "Student"),
    (6, "Laptop F", 950, 16, 1024, 1.4, "Office"),
]

# Weights: price, RAM, storage, weight, type (sum = 1.0)
WEIGHTS = (0.4, 0.2, 0.1, 0.1, 0.2)


def ranges():
    """Max - min of each numeric attribute over the catalog."""
    out = []
    for col in (2, 3, 4, 5):
        values = [row[col] for row in CATALOG]
        out.append(max(values) - min(values))
    return out


def similarity(row, req, rng):
    """Weighted sum of local similarities, each in [0, 1]."""
    local = [1 - abs(row[2 + i] - req[i]) / rng[i] for i in range(4)]
    local.append(1.0 if row[6].lower() == req[4].lower() else 0.0)
    return sum(s * w for s, w in zip(local, WEIGHTS))


def main():
    print("Name:", STUDENT_NAME)
    print("ID:", STUDENT_ID)
    print("Docker Hub:", DOCKER_USER)

    budget = float(input("Budget (USD): "))
    ram = float(input("RAM (GB): "))
    storage = float(input("Storage (GB): "))
    weight = float(input("Max weight (kg): "))
    kind = input("Type (Gaming/Office/Student): ").strip()
    req = (budget, ram, storage, weight, kind)

    rng = ranges()
    scored = [(similarity(row, req, rng), row) for row in CATALOG]
    scored.sort(key=lambda t: (-t[0], t[1][0]))

    print("Top 3 recommendations:")
    for rank, (score, row) in enumerate(scored[:3], start=1):
        print(f"{rank}. {row[1]} - similarity {score:.2f}")


if __name__ == "__main__":
    main()
