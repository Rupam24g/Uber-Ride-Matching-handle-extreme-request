# Bengaluru 7 PM Ride-Booking Surge — Uber-Style System & Product Case Study

**Portfolio project | Product Thinking · System Design · Queueing · Geospatial Matching · Reliability**

An independent case study of a hypothetical ride-hailing marketplace facing a concentrated evening demand spike in Bengaluru.

## Scenario
At approximately 7 PM, when office shifts end, 1,000 riders across selected industrial and business areas attempt to book cabs within a short period. The system must accept requests, find nearby eligible drivers, avoid double assignments and remain responsive during the burst.

The 1,000-request figure is a scenario input for design and load testing—not a measured Bengaluru demand statistic.

## Core problem
A synchronous booking flow that performs authentication, database writes, geospatial search, driver ranking, notifications and confirmation before responding can overload critical services. The design separates request acceptance from asynchronous matching.

## Proposed architecture
1. API gateway for authentication, validation, rate limiting and routing.
2. Stateless booking API that durably records a request and returns a request ID.
3. Durable message queue to absorb bursts and buffer matching work.
4. Geographic partitioning by service zone or geohash.
5. Geospatial driver index for nearby eligible-driver lookup.
6. Horizontally scaled matching workers.
7. Atomic driver reservation/lease to prevent double assignment.
8. Asynchronous driver notifications and rider status updates.
9. Backpressure, autoscaling, circuit breakers and graceful degradation.
10. Observability for queue age, latency, worker saturation and supply-demand balance.

## Key design principle
Do not perform the entire matching workflow synchronously in the booking API. Acknowledge and persist the request quickly, queue matching work, scale workers horizontally and enforce atomic driver assignment.

A queue protects the service from short bursts; it does not create more drivers. When supply is insufficient, the product must communicate realistic wait times, expand search within bounded rules and provide a clear no-driver outcome.

## Core project artefacts
- Product Requirements Document
- High-level architecture and request flow
- Sequence diagram
- Ride booking state model
- Metrics and proposed service-level objectives
- 1,000-request burst load-test plan
- Peak-hour operations runbook
- Risk register
- SQL ride-funnel and matching analysis examples

## Proposed test measures
- Booking API p95 latency
- Accepted request durability
- Queue depth and oldest-message age
- Matching latency
- Driver offer acceptance rate
- Duplicate active driver assignments
- No-driver rate and rider cancellation
- Driver location freshness
- Demand/supply ratio by zone

## Important disclosure
This is an independent educational case study. It is not an Uber project and does not claim to describe Uber's internal architecture, algorithms, traffic or operational data. Service targets and traffic volumes are proposed test assumptions, not measured production results.

## Interview narrative
"I designed a peak-hour ride-booking workflow for a hypothetical Bengaluru demand spike. I focused on protecting the booking API, buffering bursts with a durable queue, matching through geospatial search, preventing double assignment with atomic reservations and defining customer-facing states and operational SLOs."
