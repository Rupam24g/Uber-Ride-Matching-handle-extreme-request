# Load-test plan

## Scenario inputs
Default script scenario: 1,000 generated requests arriving uniformly over 60 simulated seconds, 350 generated drivers, 4 km candidate radius, fixed random seed. These are configurable synthetic inputs—not observed traffic or supply.

## Test stages
1. Baseline: 50 requests, confirm output schema and invariants.
2. Burst: 1,000 requests over 60 seconds.
3. Stress: 5,000 and 10,000 requests; observe processing time and memory.
4. Supply constraint: hold requests constant while reducing drivers.
5. Spatial constraint: vary candidate radius and zone density.
6. Failure tests (future distributed implementation): worker restart, queue redelivery, driver lease timeout and notification failure.

## Invariants
- A driver must not be assigned to more than one request in the same simulation run.
- Every input request appears exactly once in the output.
- Each matched pickup distance is within the configured radius.
- Unmatched requests remain explicitly unmatched.

## Metrics
Match rate, unmatched count, mean/p95 pickup distance, simulation runtime and driver utilisation. For a distributed implementation add API p95/p99, queue age, worker throughput, lease conflicts and retry/dead-letter counts.

## Limits
The current script is a sequential greedy baseline. It does not model road-network travel time, traffic, driver acceptance, cancellations, surge pricing, dispatch fairness or distributed concurrency. Results must not be described as production-grade marketplace performance.
