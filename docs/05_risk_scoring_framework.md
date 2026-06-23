# Risk Scoring Framework

## Objective

The framework quantifies initiative failure risk using a composite scoring model.

---

## Components

| Component             | Weight |
| --------------------- | ------ |
| Risk Pressure Score   | 40%    |
| Execution Drift Score | 30%    |
| Health Score Decline  | 30%    |

---

## Formula

Failure Probability Score:

```text
(Risk Pressure × 0.40)
+ (Execution Drift × 0.30)
+ ((100 − Health Score) × 0.30)
```

---

## Risk Categories

| Score Range | Category      |
| ----------- | ------------- |
| 0–39        | Low Risk      |
| 40–59       | Moderate Risk |
| 60–79       | High Risk     |
| 80–100      | Critical Risk |

---

## Early Warning Signals

* Increasing risk pressure
* Declining health scores
* Repeated milestone delays
* Growing budget overruns
* Rising execution drift

---

## Executive Actions

| Category      | Recommended Action     |
| ------------- | ---------------------- |
| Low Risk      | Monitor                |
| Moderate Risk | Review monthly         |
| High Risk     | Escalate               |
| Critical Risk | Immediate intervention |
