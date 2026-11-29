# Bengaluru 7 PM Ride-Booking Surge — Uber-Style System & Product Case Study

Independent portfolio case study for a hypothetical ride-hailing marketplace peak-demand event. Scenario input: 1,000 requests arriving in a short burst; this is a test assumption, not measured Bengaluru demand.

## Focus
- Durable request acceptance and asynchronous matching
- Geographic partitioning and nearby-driver candidate search
- Atomic driver reservation to prevent double assignment
- Queue backpressure, timeouts, retries and customer-visible states
- Synthetic burst simulation and load-test plan

## Run
```bash
pip install -r requirements.txt
python src/simulate_matching.py --requests 1000 --drivers 350 --seed 7 --output outputs
```

The simulation uses generated coordinates and configurable assumptions. Results are synthetic—not Uber production performance or actual Bengaluru service levels.

## Files
- `src/simulate_matching.py` — reproducible greedy matching baseline.
- `docs/architecture.md` — proposed asynchronous architecture.
- `docs/load_test_plan.md` — burst and invariant test plan.

## Disclosure
Not affiliated with Uber and does not describe Uber's internal systems. Generated data and simulation outputs are synthetic.
