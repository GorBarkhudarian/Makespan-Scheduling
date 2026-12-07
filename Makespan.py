
import heapq
import time
import math


# 1. Lower bound
def lower_bound(jobs, m):
    return max(
        math.ceil(sum(jobs) / m),
        max(jobs, default=0)
    )


# 2. Greedy scheduling algorithms
def schedule(jobs, m, method="LPT"):

    if m < 1 or any(p <= 0 for p in jobs):
        raise ValueError("Invalid input")

    jobs = list(jobs)

    if method == "LPT":
        jobs.sort(reverse=True)

    elif method == "SPT":
        jobs.sort()

    elif method != "LS":
        raise ValueError("Unknown algorithm")

    machines = [(0, i) for i in range(m)]
    heapq.heapify(machines)

    assignments = [[] for _ in range(m)]
    workloads = [0] * m

    for job in jobs:

        load, i = heapq.heappop(machines)

        assignments[i].append(job)
        workloads[i] = load + job

        heapq.heappush(
            machines, (workloads[i], i)
        )

    return assignments, workloads, max(workloads)


# 3. Exact optimization: Branch and Bound
def exact_optimization(jobs, m):

    jobs = sorted(jobs, reverse=True)

    best = schedule(jobs, m, "LPT")[2]
    lb = lower_bound(jobs, m)

    workloads = [0] * m

    def search(index):

        nonlocal best

        if best == lb:
            return

        if index == len(jobs):
            best = min(best, max(workloads))
            return

        visited = set()

        for i in range(m):

            if workloads[i] in visited:
                continue

            visited.add(workloads[i])

            if workloads[i] + jobs[index] >= best:
                continue

            workloads[i] += jobs[index]

            search(index + 1)

            workloads[i] -= jobs[index]

    search(0)

    return best


# 4. Machine utilization
def utilization(jobs, m, makespan):

    if makespan == 0:
        return 0

    return 100 * sum(jobs) / (m * makespan)


# 5. Correctness validation
def validate(jobs, assignments, workloads, makespan):

    assigned_jobs = [
        job
        for machine in assignments
        for job in machine
    ]

    return (
        sorted(assigned_jobs) == sorted(jobs)
        and workloads == [sum(a) for a in assignments]
        and makespan == max(workloads)
    )


# 6. Experimental comparison
def compare(jobs, m):

    print("\nJobs:", jobs)
    print("Machines:", m)
    print("Lower bound:", lower_bound(jobs, m))

    optimum = exact_optimization(jobs, m)

    print("Optimal makespan:", optimum)

    for method in ["LS", "LPT", "SPT"]:

        start = time.perf_counter()

        assignments, workloads, makespan = schedule(
            jobs, m, method
        )

        elapsed = (time.perf_counter() - start) * 1000

        ratio = makespan / optimum if optimum else 1

        print("\nAlgorithm:", method)

        for i in range(m):
            print(
                f"Machine {i + 1}: {assignments[i]}"
                f" | Workload: {workloads[i]}"
            )

        print("Makespan:", makespan)
        print("Approximation ratio:", round(ratio, 4))
        print("Execution time:", round(elapsed, 4), "ms")
        print(
            "Utilization:",
            round(utilization(jobs, m, makespan), 2),
            "%"
        )
        print(
            "Valid schedule:",
            validate(jobs, assignments, workloads, makespan)
        )


# 7. Main program
if __name__ == "__main__":

    test_cases = [
        ([90, 80, 70, 60, 50, 40], 3),
        ([1, 1, 1, 1, 4], 2),
        ([3, 3, 2, 2, 2], 2),
        ([5, 5, 5], 5),
        ([8, 3, 2], 1)
    ]

    for jobs, m in test_cases:

        print("\n" + "=" * 50)

        compare(jobs, m)
