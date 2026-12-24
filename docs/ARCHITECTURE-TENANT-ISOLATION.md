# Architecture: Tenant Isolation + Generalized Learning
## Two-Layer Intelligence System for Customs-as-a-Service

**Date:** 2026-12-23  
**Status:** Architecture Complete  
**Purpose:** Define the data/AI architecture that protects customer data while creating network effects

---

## Executive Summary

We're building a **technology company that just happens to do customs brokerage**. The architecture reflects this:

- **Layer 1: Tenant Isolation** — Per-customer data, models, and learning. No cross-customer contamination.
- **Layer 2: Generalized Learning** — Aggregate patterns, anonymized trade intelligence. Benefits all customers equally.

**The QF Parallel:** We generalize like we do with QubitForge — extract patterns, don't cross streams. Every customer makes the system smarter, but no customer's specific data leaks.

**The Result:** Network effects without privacy violations. AI-native architecture that traditional brokers can't replicate.

---

## The Two-Layer Architecture

### Layer 1: Tenant Isolation (Per-Customer)

**What it is:**
- Each customer's data is isolated in their own database
- Each customer's AI model is fine-tuned on their data only
- Each customer's learning directly benefits them
- **No cross-customer data access**

**Why it matters:**
- Customers trust us with their data because it doesn't leak
- Competitive confidentiality (Customer A and Customer B might be competitors)
- Regulatory compliance (data residency, privacy laws)
- **This is table stakes** — every enterprise SaaS does this

**Implementation:**
```
Customer A Database (Isolated)
├── Entries (all customs filings)
├── Classifications (HS codes, duty calculations)
├── Supplier relationships
├── Trade patterns
├── Audit history
└── Encrypted, no cross-access

Customer A Model (Fine-tuned)
├── Trained on A's data only
├── Learns A's specific patterns
├── Example: "A's stainless steel bolts → HTS 7318.15.20"
└── No transfer to other customers
```

### Layer 2: Generalized Learning (Global)

**What it is:**
- Aggregate patterns across all customers (anonymized)
- Global classification model trained on generalized intelligence
- Tariff change predictions benefit all customers
- Trade flow intelligence extracted from the entire market
- **No PII, no customer-specific data**

**Why it matters:**
- Network effects — more customers → smarter global model → better service → more customers
- Competitive moat — traditional brokers don't have this
- AI-native advantage — not bolted-on AI, core architecture

**Implementation:**
```
Global Intelligence Layer (Anonymized)
├── Aggregate classification patterns
│   └── "Chinese fasteners → HTS 7318.xxxx" (no customer info)
├── Tariff change predictions
│   └── "Section 301 on steel → +25% duty" (market-wide)
├── Trade flow intelligence
│   └── "Mid-market importers prefer drawback recovery" (generalized)
├── Risk scoring models
│   └── "High-risk origin countries" (anonymized patterns)
└── Generalized, no PII, no customer-specific data

Global Model (Trained on Aggregated Data)
├── Trained on anonymized patterns across all customers
├── Generalizes trade intelligence
├── Benefits all customers equally
├── Example: "Steel fasteners from China → HTS 7318.xxxx" (not A's specific data)
└── Improves over time as more customers join
```

---

## How It Works: The Learning Flow

### Example 1: Classification

**Customer A imports "stainless steel bolts from China"**

1. **Tenant Isolation:**
   - Entry stored in Customer A's isolated database
   - Classification: HTS 7318.15.20 (95% confidence)
   - Customer A's model learns this specific pattern

2. **Generalized Learning:**
   - Pattern extracted: "stainless steel fasteners from China → HTS 7318.15.20"
   - Added to global intelligence layer (anonymized)
   - Global model updated with this pattern

3. **Benefit to All Customers:**
   - Customer B imports "steel bolts from China"
   - Global model suggests HTS 7318.15.20 (based on generalized pattern)
   - Customer B benefits from the global intelligence, not Customer A's specific data

**Result:** Customer A's data stays isolated, but the generalized pattern benefits everyone.

### Example 2: Tariff Monitoring

**Customer A gets hit with a new Section 301 tariff on Chinese steel**

1. **Tenant Isolation:**
   - Customer A's alert is specific to their shipments
   - Customer A's supplier relationships don't leak

2. **Generalized Learning:**
   - Pattern detected: "Section 301 on steel → +25% duty"
   - Market-wide prediction added to global intelligence
   - All customers importing steel get alerted

3. **Benefit to All Customers:**
   - Customer B imports steel from China
   - Customer B gets the same alert (generalized, not A-specific)
   - Customer B benefits from the market-wide intelligence

**Result:** Customer A's specific supplier data doesn't leak, but the market-wide pattern benefits everyone.

### Example 3: Risk Scoring

**Customer A has a high audit rate (5% of entries flagged)**

1. **Tenant Isolation:**
   - Customer A's audit history is isolated
   - Customer A's risk profile is specific to them

2. **Generalized Learning:**
   - Pattern extracted: "High audit rate on certain HTS codes"
   - Generalized risk model updated (anonymized)
   - No customer-specific data shared

3. **Benefit to All Customers:**
   - Global risk model improves
   - All customers benefit from better risk scoring
   - But no one's specific audit data leaks

**Result:** Customer A's risk profile stays isolated, but the generalized pattern improves the global model.

---

## The QF Parallel

You already understand this with QubitForge:

### QF Architecture
- **Project-specific facts** → isolated per project
- **Generalized patterns** → shared across projects (anonymized)
- **Result:** Every project makes QF smarter, but no project leaks to another

### Our Architecture
- **Customer-specific entries** → isolated per customer
- **Generalized trade patterns** → shared across customers (anonymized)
- **Result:** Every customer makes us smarter, but no customer leaks to another

**The parallel:**
- QF: Generalize like we do with QF
- Us: Generalize like we do with QF

---

## The Technical Implementation

### Data Layer

```
Tenant Database (Per Customer)
├── Customer A's entries
├── Customer A's classifications
├── Customer A's duty calculations
├── Customer A's audit history
├── Customer A's supplier relationships
└── Isolated, encrypted, no cross-access

Global Intelligence Layer (Anonymized)
├── Aggregate classification patterns
├── Tariff change predictions
├── Trade flow intelligence
├── Risk scoring models
└── Generalized, no PII, no customer-specific data
```

### AI Layer

```
Per-Customer Model (Fine-tuned)
├── Trained on Customer A's data only
├── Learns A's specific patterns
├── No transfer to other customers
├── Example: A's "stainless steel bolts" classification
└── Improves over time as A's data grows

Global Model (Trained on Aggregated Data)
├── Trained on anonymized patterns across all customers
├── Generalizes trade intelligence
├── Benefits all customers equally
├── Example: "Chinese fasteners → HTS 7318.xxxx" pattern
└── Improves as more customers join
```

### Learning Flow

```
Customer A Entry
    ↓
Tenant Database (Isolated)
    ↓
Per-Customer Model (Fine-tuned)
    ↓
Generalized Pattern Extraction (Anonymized)
    ↓
Global Intelligence Layer
    ↓
Benefits All Customers (Anonymized)
```

---

## The Customer-Facing Promise

**What we tell customers:**

> "We learn from your flows and apply that directly to you. Your data never crosses to other customers.
>
> But here's the secret: every customer makes the system smarter for everyone. We extract **generalized trade intelligence** — patterns, not your specific data.
>
> It's like QubitForge: we generalize like we do with QF and have an iterative/memory/intelligence/self-learning aspect for all of the business.
>
> **You get:**
> - Your data, isolated and secure
> - Direct learning from your flows
> - Benefit from global intelligence (anonymized)
> - No cross-customer contamination
>
> **Everyone gets:**
> - Smarter classification over time
> - Better tariff predictions
> - Improved risk scoring
> - But no one's specific data leaks"

---

## The Competitive Advantage

### vs. Traditional Brokers
- **They:** Learn from Customer A, but it stays with Customer A (no network effects)
- **Us:** Learn from Customer A, generalize to benefit everyone (network effects)

### vs. Altana
- **Altana:** Sells aggregated data to brokers (no liability, no license)
- **Us:** Use aggregated data to BE the broker (liability + license + network effects)

### vs. Flexport
- **Flexport:** Enterprise-focused, inconsistent service
- **Us:** Mid-market focus, consistent AI-native service, data flywheel

---

## The Moat

**This architecture creates a moat that traditional brokers can't replicate:**

1. **Data network effects**
   - More customers → smarter global model → better service → more customers
   - Traditional brokers don't have this flywheel

2. **Tenant isolation**
   - Customers trust us with their data because it doesn't leak
   - Competitive confidentiality (A and B might be competitors)

3. **Generalized intelligence**
   - We benefit from patterns across the entire market
   - Traditional brokers only learn from their own customers

4. **AI-native architecture**
   - Not bolted-on AI like Tier-1 giants
   - Core to the product, not an add-on

---

## The Implementation Plan

### Phase 1: Tenant Isolation (MVP)
- Per-customer database isolation
- Per-customer fine-tuned models
- No cross-customer data access
- **Timeline:** 3-6 months

### Phase 2: Generalized Learning
- Aggregate pattern extraction (anonymized)
- Global intelligence layer
- Generalized classification model
- **Timeline:** 6-12 months

### Phase 3: Network Effects
- More customers → smarter global model
- Better accuracy → more customers
- Data flywheel kicks in
- **Timeline:** 12-18 months

### Phase 4: Competitive Moat
- 95%+ classification accuracy (vs. 70% industry)
- Real-time tariff monitoring
- Duty drawback recovery
- **We're not a broker with AI. We're an AI company that got licensed.**
- **Timeline:** 18-24 months

---

## Conclusion

**"We learn from your flows and apply that to you. We don't 'cross streams' between customers. We generalize like we do with QF and have an iterative/memory/intelligence/self-learning aspect for all of the business."**

This is the architecture that:
- Protects customer data (tenant isolation)
- Creates network effects (generalized learning)
- Builds a competitive moat (AI-native + data flywheel)
- Scales without crossing streams (QF parallel)

**This is how we become a technology company that just happens to do customs brokerage.**

The two-layer architecture is not just a technical implementation — it's the **business model**. Traditional brokers don't have this. Altana doesn't have this. Flexport doesn't have this.

**We do.**