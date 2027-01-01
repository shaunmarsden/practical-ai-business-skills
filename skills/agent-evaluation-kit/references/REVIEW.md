# Human review and methodology

## What the tool measures

For a frozen JSON case set, it checks whether each specified field exactly matches the expected value. It also detects missing cases, duplicates, unexpected IDs and critical-case mismatches.

## What it does not measure

Meaning, citation support, natural-language truth, safe treatment of a person, fairness, security, prompt injection resilience, or generalisation. The examples are fictional and intentionally tiny. Do not report model performance from them.

## Before a real-world use

- Obtain authority to test with appropriately protected data.
- Agree criteria, bad outcomes and escalation requirements before collecting results.
- Compare against a useful basic non-AI approach and a careful general-purpose prompt using the same cases where feasible.
- Hold out independent examples that were not used to design or tune the agent.
- Inspect raw results and retain model/version identifiers, time, settings and cost where available.
- Ask an independent reviewer to inspect qualitative behaviour and false confidence.
- Retest after material updates and record known failures.

