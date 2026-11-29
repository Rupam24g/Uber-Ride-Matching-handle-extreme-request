# Peak-demand ride matching architecture

## Request flow
1. API gateway authenticates, validates and rate-limits.
2. Booking API creates a durable request record and returns a request ID.
3. Request event is published to a durable queue (transactional outbox pattern recommended).
4. Geographic partition routes work to a zone-specific matching worker pool.
5. Worker queries a geospatial index for eligible nearby drivers.
6. Driver reservation service performs an atomic compare-and-set/lease.
7. Driver offer is sent asynchronously; acceptance/decline/timeout updates state.
8. Rider receives status updates; retries are idempotent.

## Reliability patterns
- Durable queue with bounded retry and dead-letter queue.
- Idempotency key for booking creation and driver assignment.
- Atomic driver lease with expiry to avoid double assignment.
- Outbox/inbox or equivalent deduplication for event delivery.
- Backpressure and admission control when queue age grows.
- Circuit breakers around dependent services.
- Reconciliation worker for stuck request/driver states.

## Important trade-off
A queue absorbs bursts but cannot increase driver supply. If demand exceeds available drivers, the system must expose honest wait/no-driver states rather than promise a match.

## Suggested observability
Track request acceptance latency, queue depth/oldest age, worker throughput, candidate-search latency, driver lease conflicts, offer acceptance, match latency, unmatched rate, stale driver-location rate and cancellation.

## Production caveat
This is a conceptual architecture for a portfolio case study, not a description of Uber's internal architecture.
