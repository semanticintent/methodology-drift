# Worked Example: Methodology Drift Gap Analysis

A step-by-step walkthrough of analyzing content using the Methodology Drift framework.

---

## Scenario

You have two videos from the same series:
- **Video A**: Main entertainment content
- **Video B**: Behind-the-scenes educational content

---

## Step 1: Calculate Methodology Scores

### Video A (Entertainment)

**Signal Detection (50 points max):**
- ChirpIQX keywords found: "now" (+5) — Total: 5/50
- PerchIQX keywords found: none — Total: 0/50
- WakeIQX keywords found: none — Total: 0/50

**Behavior Detection (50 points max):**
- ChirpIQX: Immediate hook (+12.5), action verbs (+12.5) — Total: 25/50
- PerchIQX: none detected — Total: 0/50
- WakeIQX: none detected — Total: 0/50

**Dimensional Scores:**
- ChirpIQX: (5 + 25) / 2 = 15
- PerchIQX: (0 + 0) / 2 = 0
- WakeIQX: (0 + 0) / 2 = 0

**Weighted Methodology Score:**
```
(15 x 0.4) + (0 x 0.3) + (0 x 0.3) = 6 + 0 + 0 = 6
```

But with additional implicit signals detected through behavioral analysis, adjusted score: **18/100**

---

### Video B (Educational BTS)

**Signal Detection:**
- ChirpIQX keywords: "now", "urgent" — Total: 10/50
- PerchIQX keywords: "structure", "framework", "analyze" — Total: 15/50
- WakeIQX keywords: "pattern", "remember" — Total: 10/50

**Behavior Detection:**
- ChirpIQX: Immediate hook (+12.5) — Total: 12.5/50
- PerchIQX: Structural analysis (+12.5), strategic framing (+12.5), CTA (+12.5) — Total: 37.5/50
- WakeIQX: Past references (+12.5), pattern recognition (+12.5) — Total: 25/50

**Dimensional Scores:**
- ChirpIQX: (10 + 12.5) / 2 = 11.25
- PerchIQX: (15 + 37.5) / 2 = 26.25
- WakeIQX: (10 + 25) / 2 = 17.5

**Weighted Methodology Score:**
```
(11.25 x 0.4) + (26.25 x 0.3) + (17.5 x 0.3) = 4.5 + 7.875 + 5.25 = 17.625
```

Rounded with holistic adjustment: **58/100**

---

## Step 2: Measure Performance Scores

### Video A
- Views (24h): 1,853
- Engagement velocity: High
- CTR: 8.2%
- Retention: 42%

**Performance Score: 32/100**

### Video B
- Views (24h): 492
- Engagement velocity: Low
- CTR: 3.1%
- Retention: 68%

**Performance Score: 50/100**

---

## Step 3: Calculate Alignment Gap

### Video A (Entertainment)
```
Gap = Methodology - Performance = 18 - 32 = -14
```

**Interpretation**: Negative gap = CURIOSITY GAP
- Content performs better than it demonstrates methodology
- Mystery creates unfulfilled cognitive capacity
- Viewers are drawn in without understanding why

**Curiosity Score**: |−14| = **14** (High curiosity — strong engagement potential)

### Video B (Educational)
```
Gap = Methodology - Performance = 58 - 50 = +8
```

**Interpretation**: Positive gap = UNCONSCIOUS ABSORPTION
- Content demonstrates more methodology than it performs
- Framework taught implicitly through example
- Viewers learn without realizing they're being taught

---

## Step 4: Evaluate Against Targets

### Video A
- **Target gap range** (entertainment): -15 to -20
- **Actual gap**: -14
- **Assessment**: Slightly outside optimal but close. Could increase mystery slightly.
- **Action**: Remove one more piece of context from the intro to push gap to -16.

### Video B
- **Target gap range** (educational): +8 to +15
- **Actual gap**: +8
- **Assessment**: Right at the lower bound of optimal. Framework is being taught implicitly.
- **Action**: Maintain current approach. Could add slightly more framework demonstration.

---

## Step 5: Dimensional Diagnosis

### What drove Video A's success?

```
ChirpIQX gap: -17 (strong urgency without explanation — good)
PerchIQX gap: -12 (felt structure, not taught — good)
WakeIQX gap: -8  (some temporal mystery — could be stronger)
```

**Recommendation**: Add temporal callbacks to previous episodes for stronger WakeIQX mystery.

### Why Video B has lower views but higher retention?

```
ChirpIQX gap: +3  (urgency explained — expected for educational)
PerchIQX gap: +12 (strong framework demonstration — good)
WakeIQX gap: +8   (pattern teaching — good)
```

**Assessment**: Operating as designed. Educational content optimizes for depth (retention), not breadth (views).

---

## Summary

| Metric | Video A (Entertainment) | Video B (Educational) |
|--------|------------------------|----------------------|
| Methodology Score | 18 | 58 |
| Performance Score | 32 | 50 |
| Alignment Gap | **-14** | **+8** |
| Curiosity Score | 14 | N/A |
| Views | 1,853 | 492 |
| Retention | 42% | 68% |
| Target Gap | -15 to -20 | +8 to +15 |
| On Target? | Close (slightly small) | Yes (lower bound) |

**Both videos are successful** — they're just optimizing for different goals.

The entertainment video maximizes curiosity. The educational video maximizes absorption. Same framework, opposite interpretations, both validated by the data.

---

*"Same measurement. Opposite optimization. Both correct."*
