# Free-First Compute Policy

**Status:** Project requirement  
**Policy:** Zero mandatory paid services

## 1. Requirement

The project must remain usable without purchasing:
- cloud compute or GPU time;
- hosted inference/API credits;
- paid software subscriptions;
- proprietary development tools;
- paid CI minutes as a required path.

No core feature may require a credit card, paid API key, or paid account.

## 2. Important distinction

The project can guarantee that its own architecture does not require paid services. It cannot guarantee that third-party free compute is unlimited, continuously available, or permanently offered. Free tiers may change quotas, restrict hardware, require queues, suspend sessions, or change terms.

Therefore:
- CPU execution is mandatory and must remain functional.
- Free GPU compute is opportunistic acceleration, not a dependency.
- Jobs must be restartable and checkpoint-aware where practical.
- A provider outage must not corrupt local inputs or job state.
- A user must be warned before any workflow could incur a charge.

## 3. Provider integration policy

Every provider adapter must declare:
- provider and service name;
- supported execution mode (local, notebook, hosted API, or batch);
- free-tier status and known limits, with a date of verification;
- whether an account or payment method is required;
- data-processing and retention terms;
- supported modalities, frameworks, and model requirements;
- interruption, timeout, and checkpoint behavior;
- whether execution is interactive or unattended.

A provider must not be described as "free" solely because it offers trial credits.

## 4. Initial provider strategy

### Required
- Local CPU backend using open-source dependencies.

### Optional, user-initiated
- Kaggle notebooks.
- Google Colab notebooks.
- Other research/education compute environments that meet the policy.

### Conditional
- Hosted model APIs or GPU endpoints only when a genuine no-cost tier exists, its terms are compatible with the intended use, and no payment method or automatic billing is required.

NVIDIA software, model catalogs, and hosted endpoints must be assessed individually. The presence of an NVIDIA-branded model or developer program does not imply free GPU infrastructure or unlimited execution.

## 5. No surprise billing

The application must not:
- silently upgrade to a paid tier;
- store or request paid API credentials for the core workflow;
- enable metered services by default;
- retry through a paid endpoint after a free provider fails.

If an optional provider can incur charges, it must be excluded from the zero-cost profile unless the user explicitly changes the project policy in a future, documented decision.

## 6. Scheduling and fallback

The scheduler may fall back only to a backend that is:
1. configured and available;
2. compatible with the job's requirements;
3. permitted by the job's data classification;
4. within the zero-mandatory-cost policy.

For notebook services, fallback may mean generating/exporting a runnable notebook for the user rather than claiming transparent background failover.

## 7. Verification

For each release, maintain a provider matrix with:
- last verification date;
- free-tier conditions;
- account/payment requirements;
- supported hardware;
- privacy constraints;
- known limitations.

If a provider's terms or free tier cannot be verified, mark it "unverified" and do not make a free-availability promise.
