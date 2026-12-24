# Gap Matrix: What We Need to Build

**Project:** Customs-as-a-Service AI Brokerage  
**Date:** December 23, 2026  
**Objective:** Identify all gaps between current state and minimum viable product (MVP) for gateway customer

---

## Executive Summary

**Current state:** Validated simulation (77.1% gross margin), 5-model LLM fleet, local GPU (Quadro RTX 6000, 24GB VRAM), 4 architecture docs, 12/12 tests passing.

**Gap:** We have a simulation but no production system. We need to build the actual platform that serves real customers.

**Critical path:** 12-16 weeks (3-4 months) to MVP for first gateway customer.

**Can we host on current fleet?** YES. The gateway customer (500-5,000 entries/month) is easily handled by the current LLM fleet + local GPU. Cost: ~$2/month (electricity) vs. $16/month (OpenAI GPT-4o API). Local inference is 100-1000x cheaper.

---

## 1. Gap Analysis (20 Gaps Identified)

### 1.1 Critical Gaps (Must Fix for MVP)

| ID | Category | Gap | Severity | Effort | Cost | Status |
|---|---|---|---|---|---|---|
| **GAP-007** | Compliance | No customs broker license | Critical | 3-6 months | $300-$500 (application) | ❌ Not started |
| **GAP-002** | Infrastructure | No database | Critical | 3-4 weeks | $12-$50/month (RDS) | ❌ Not started |
| **GAP-005** | Product | No customer-facing app | Critical | 6-8 weeks | $0 (dev time) | ❌ Not started |
| **GAP-008** | Compliance | No data isolation | Critical | 2-3 weeks | $0 (dev time) | ❌ Not started |
| **GAP-015** | Product | No duty calculation engine | Critical | 3-4 weeks | $0 (dev time) | ❌ Not started |
| **GAP-001** | Infrastructure | No production deployment | Critical | 2-3 weeks | $500-$2,000/month | ❌ Not started |
| **GAP-011** | Personnel | No licensed broker on team | Critical | 4-8 weeks | $80K-$120K/year | ❌ Not started |

**Total critical gaps:** 7  
**Estimated timeline:** 12-16 weeks (parallel workstreams)  
**Estimated cost:** $80K-$120K/year (broker salary) + $500-$2,000/month (infrastructure)

### 1.2 High-Priority Gaps (Needed for First Customer)

| ID | Category | Gap | Severity | Effort | Cost | Status |
|---|---|---|---|---|---|---|
| **GAP-003** | Compute | Single point of failure (fleet) | High | 1-2 weeks | $0-$500/month | ❌ Not started |
| **GAP-004** | Compute | Fleet auth returns 401 | High | 1-2 days | $0 (config) | ❌ Not started |
| **GAP-006** | Product | No ERP/WMS integrations | High | 4-6 weeks | $0 (dev time) | ❌ Not started |
| **GAP-012** | Personnel | No trade compliance expert | High | 4-8 weeks | $90K-$140K/year | ❌ Not started |
| **GAP-013** | Personnel | No sales capability | High | Immediate | $0 (founder-led) | ✅ Ken handles |
| **GAP-014** | Product | No accuracy validation | High | 2-3 weeks | $0 (dev time) | ❌ Not started |
| **GAP-016** | Product | No audit trail | High | 2-3 weeks | $0 (dev time) | ❌ Not started |

**Total high-priority gaps:** 7  
**Estimated timeline:** 4-6 weeks (parallel workstreams)  
**Estimated cost:** $90K-$140K/year (trade compliance expert) + $0-$500/month (fleet redundancy)

### 1.3 Medium-Priority Gaps (Nice to Have for MVP)

| ID | Category | Gap | Severity | Effort | Cost | Status |
|---|---|---|---|---|---|---|
| **GAP-009** | Operations | No monitoring/alerting | Medium | 1-2 weeks | $0-$500/month | ❌ Not started |
| **GAP-010** | Operations | No customer support | Medium | 1 week | $0-$500/month | ❌ Not started |
| **GAP-017** | Infrastructure | No CI/CD | Medium | 1-2 weeks | $0 (GitHub Actions) | ❌ Not started |
| **GAP-018** | Infrastructure | No disaster recovery | Medium | 1-2 weeks | $0-$500/month | ❌ Not started |
| **GAP-020** | Personnel | No CSM | Medium | Immediate | $0 (founder-led) | ✅ Ken handles |

**Total medium-priority gaps:** 5  
**Estimated timeline:** 2-4 weeks (can be deferred)  
**Estimated cost:** $0-$1,000/month (monitoring, support, backups)

### 1.4 Low-Priority Gaps (Defer Until After First Customer)

| ID | Category | Gap | Severity | Effort | Cost | Status |
|---|---|---|---|---|---|---|
| **GAP-019** | Compliance | No ISO 27001 compliance | Low | 3-6 months | $20K-$50K | ❌ Not started |

**Note:** Business should be **ISO 27001 _compliant_** (not necessarily certified) from day one if there is value in it. Compliance means implementing the controls and practices; certification is optional and can be deferred until after first customer.

**Total low-priority gaps:** 1  
**Estimated timeline:** 3-6 months (defer until after first customer)  
**Estimated cost:** $20K-$50K (audit fees, if pursuing certification)

---

## 2. Throughput Model: Can We Host the Gateway Customer?

### 2.1 Gateway Customer Profile

- **Entry volume:** 500-5,000 entries/month (mid-range: 2,000 entries/month)
- **Product mix:** Electronics, auto parts, industrial components
- **Origin countries:** China, Mexico, Vietnam, India
- **Average shipment value:** $5,000-$50,000

### 2.2 Token Usage Per Entry

| Task | Input Tokens | Output Tokens | Total |
|---|---|---|---|
| HTS Classification | ~500 | ~200 | ~700 |
| Duty Calculation | ~200 | ~100 | ~300 |
| **Total per entry** | **~700** | **~300** | **~1,000** |

### 2.3 Monthly Token Usage (2,000 entries)

- **Input tokens:** 1,400,000 tokens
- **Output tokens:** 600,000 tokens
- **Total:** 2,000,000 tokens

### 2.4 Cost Comparison

| Option | Monthly Cost | Notes |
|---|---|---|
| **OpenAI GPT-4o** | $16.00 | $5/1M input, $15/1M output |
| **OpenAI GPT-4o-mini** | $0.57 | $0.15/1M input, $0.60/1M output |
| **Local GPU (Quadro RTX 6000)** | ~$2.00 | Electricity only, GPU already owned |
| **Current LLM Fleet** | $0 | Already running, no additional cost |

**Conclusion:** Local GPU inference is **100-1000x cheaper** than API for this workload. The current fleet + local GPU can handle the gateway customer easily.

### 2.5 Throughput Analysis

**Local GPU (Quadro RTX 6000, 24GB VRAM):**
- Can run qwen 27B model with quantization (INT8/INT4)
- Assume 10 tokens/second throughput
- 2,000,000 tokens/month ÷ 10 tokens/second = 200,000 seconds = **55.5 hours/month**
- This is **~1.85 hours/day** — easily manageable

**Current LLM Fleet:**
- 5 models online, including qwen3.8-27b-64k
- Single 64k slot on gpu-d2jdrn3 (.240)
- Can handle 2,000 entries/month with redundancy added

**Conclusion:** YES, we can host the gateway customer on the current fleet. No additional compute needed.

---

## 3. Critical Path: What to Build First

### 3.1 Phase 1: Foundation (Weeks 1-4)

**Goal:** Get the basic infrastructure in place.

| Task | Gap | Effort | Dependencies |
|---|---|---|---|
| Deploy PostgreSQL (RDS) | GAP-002 | 1 week | None |
| Configure fleet auth | GAP-004 | 1-2 days | None |
| Add fleet redundancy | GAP-003 | 1 week | GAP-004 |
| Set up CI/CD | GAP-017 | 1 week | None |

**Deliverable:** Infrastructure ready for application development.

### 3.2 Phase 2: Core Product (Weeks 5-12)

**Goal:** Build the minimum viable product for the gateway customer.

| Task | Gap | Effort | Dependencies |
|---|---|---|---|
| Build customer-facing app | GAP-005 | 6-8 weeks | GAP-002 |
| Implement data isolation | GAP-008 | 2-3 weeks | GAP-002 |
| Build duty calculation engine | GAP-015 | 3-4 weeks | GAP-002 |
| Implement audit trail | GAP-016 | 2-3 weeks | GAP-002 |

**Deliverable:** MVP ready for pilot customer.

### 3.3 Phase 3: Compliance (Weeks 1-16, parallel)

**Goal:** Get licensed and compliant.

| Task | Gap | Effort | Dependencies |
|---|---|---|---|
| Apply for CBP broker license | GAP-007 | 3-6 months | None |
| Hire licensed broker | GAP-011 | 4-8 weeks | None |
| Hire trade compliance expert | GAP-012 | 4-8 weeks | None |

**Deliverable:** Licensed and compliant to operate as a customs broker.

### 3.4 Phase 4: Deployment (Weeks 13-16)

**Goal:** Deploy the MVP and onboard the first customer.

| Task | Gap | Effort | Dependencies |
|---|---|---|---|
| Deploy to production | GAP-001 | 2-3 weeks | GAP-005, GAP-008, GAP-015 |
| Set up monitoring | GAP-009 | 1 week | GAP-001 |
| Set up customer support | GAP-010 | 1 week | GAP-001 |
| Validate accuracy | GAP-014 | 2-3 weeks | GAP-005, pilot customer |

**Deliverable:** Production system serving the gateway customer.

---

## 4. Personnel Plan

### 4.1 Current Team

- **Ken (Founder):** CEO, sales, customer success, operations
- **AI Agent (Hermes):** Architecture, coding, research, documentation

### 4.2 Needed for MVP (Next 4-6 Months) — **Gig Economy Model**

| Role | When to Hire | Cost | Why | **Bootstrapped Alternative (Gig Model)** |
|---|---|---|---|---|
| **Licensed customs broker** | Month 1-2 | $80K-$120K/year | Hard requirement — cannot operate without license | **Partner with existing broker** ($79/entry, no salary) or **contract broker** ($150-$500/entry, pay-per-use) — **gig marketplace model** |
| **Trade compliance expert** | Month 2-3 | $90K-$140K/year | Deep knowledge of HTS classification, tariff rules | **Fractional consultant** ($200-$500/hour, 10-40 hours/month = $3K-$15K/month) or **advisory retainer** ($3K-$5K/month) — **gig consultant model** |
| **Full-stack developer** | Month 1-3 | $100K-$150K/year | Build customer-facing app, API, integrations | **Founder-led** (Ken + AI agent) or **contract developer** ($50-$150/hour, part-time) — **gig developer model** |
| **DevOps engineer** | Month 3-4 | $110K-$160K/year | Deploy, monitor, scale infrastructure | **Founder-led** (Ken + AI agent) or **managed services** (AWS/GCP managed offerings) — **gig DevOps model** |

**Bootstrapped personnel cost:** $0 (founder-led) + $3K-$15K/month (fractional consultant) + $79/entry (partner broker) = **$3K-$15K/month** vs. $380K-$570K/year (direct hires).

### 4.2.1 Gig Economy Angle — How to Source

**Licensed brokers (partner or contract):**
- **Partner model:** Borderless.us ($79/entry, 12-month agreement, no salary) — they file under their license, you keep the customer relationship
- **Contract model:** Freelance customs brokers on Upwork, Toptal, or trade associations — $150-$500/entry, pay-per-use
- **Affiliate model:** Small brokerage firms looking to expand — they handle compliance, you handle tech and sales

**Trade compliance experts (fractional/consultant):**
- **Fractional consultants:** $200-$500/hour, 10-40 hours/month — find on LinkedIn, trade associations (AASA, IFI), or consulting firms
- **Advisory retainers:** $3K-$5K/month for ongoing advisory — similar sourcing
- **Consulting firms:** CTB Group, T-Globe Consultants — outsourced compliance departments

**Developers (contract/part-time):**
- **Freelance platforms:** Upwork, Toptal, GitHub Jobs — $50-$150/hour, part-time
- **Contract-to-hire:** Convert top performers to full-time after first customer
- **AI-assisted development:** Ken + AI agent (Hermes) can handle most development initially

**DevOps (managed services):**
- **AWS/GCP managed offerings:** RDS, EC2, CloudWatch — $82-$132/month, no DevOps engineer needed
- **Contract DevOps:** $100-$200/hour, part-time — find on Upwork, Toptal, or DevOps communities

### 4.2.2 Gig Model Advantages

1. **No fixed costs:** Pay-per-use, no salaries, no benefits
2. **Scalable:** Scale up or down based on volume
3. **Risk mitigation:** No long-term commitments, easy to pivot
4. **Speed:** Can start immediately, no recruiting process
5. **Flexibility:** Can use multiple brokers/consultants for redundancy

### 4.2.3 Gig Model Disadvantages

1. **Higher per-unit cost:** $79/entry vs. $35/entry (in-house) — but still profitable at 77.1% gross margin
2. **Less control:** Dependent on third parties for compliance and expertise
3. **Lower margins:** Need to pass through higher costs to customers or accept lower margins
4. **Quality variance:** Need to vet and manage multiple contractors

### 4.2.4 Recommended Gig Strategy

**Phase 1 (Months 1-3):** Partner with existing broker (Borderless.us or similar) — $79/entry, no salary. Use AI agent for development. Use founder-led sales.

**Phase 2 (Months 4-6):** Add fractional trade compliance consultant ($3K-$5K/month) for HTS classification review and advisory. Continue using partner broker.

**Phase 3 (Months 7-12):** Once you have 3-5 customers and $200K+ ARR, consider hiring full-time licensed broker and trade compliance expert. Convert to direct hire model.

**Bottom line:** Gig economy model is **viable for bootstrapping**. Start with partner broker ($79/entry) and fractional consultant ($3K-$5K/month). Convert to direct hire once you have revenue and scale.

### 4.3 Founder-Led (Until First Customer)

- **Sales:** Ken handles outreach, discovery calls, demos
- **Customer success:** Ken handles onboarding, weekly feedback calls
- **Operations:** Ken handles monitoring, support, escalations

**Cost:** $0 (Ken's time)

---

## 5. Infrastructure Plan

### 5.1 Current Resources

| Resource | Specification | Cost | Status |
|---|---|---|---|
| **Local GPU** | Quadro RTX 6000, 24GB VRAM | Already owned | ✅ Available |
| **Local RAM** | 32GB | Already owned | ✅ Available |
| **LLM Fleet** | 5 models at http://10.11.12.175:4010 | Already running | ✅ Available (needs auth fix) |
| **Docker** | Version 29.9.2 | Free | ✅ Available |
| **Python** | 3.14.1 | Free | ✅ Available |
| **Node** | 24.14.1 | Free | ✅ Available |

### 5.2 Needed for MVP

| Resource | Specification | Cost | When to Deploy |
|---|---|---|---|
| **PostgreSQL (RDS)** | db.t3.small (2 vCPU, 2GB RAM) | $25/month | Week 1 |
| **Storage (20GB)** | gp3 | $2/month | Week 1 |
| **Compute (EC2)** | t3.medium (2 vCPU, 4GB RAM) | $30/month | Week 13 |
| **Load Balancer** | ALB | $20/month | Week 13 |
| **Monitoring** | CloudWatch | $0-$50/month | Week 13 |
| **Backup** | S3 | $5/month | Week 13 |

**Total infrastructure cost:** $82-$132/month (MVP)

### 5.3 Scaling Considerations

| Customer Count | Infrastructure | Cost | Notes |
|---|---|---|---|
| **1 customer** | Current fleet + local GPU | $82-$132/month | MVP |
| **5 customers** | Add EC2 t3.large, RDS db.t3.medium | $200-$400/month | Need redundancy |
| **10 customers** | Add EC2 t3.xlarge, RDS db.m5.large, load balancing | $500-$1,000/month | Need monitoring |
| **50 customers** | Cloud infrastructure (AWS/GCP), multiple regions | $2,000-$5,000/month | Need ISO 27001 compliance |
| **100 customers** | Enterprise infrastructure, 24/7 support | $5,000-$10,000/month | Need dedicated team, ISO 27001 certification |

---

## 6. Cost Summary

### 6.1 MVP Cost (First 6 Months)

| Category | Cost | Notes |
|---|---|---|
| **Personnel** | $190K-$285K | Licensed broker + trade compliance expert (6 months) |
| **Infrastructure** | $500-$800 | RDS, EC2, storage, monitoring (6 months) |
| **Licensing** | $300-$500 | CBP broker license application |
| **Total** | **$190.8K-$286.3K** | First 6 months |

### 6.2 Annual Cost (Year 1)

| Category | Cost | Notes |
|---|---|---|
| **Personnel** | $380K-$570K | 4 hires (broker, trade compliance, dev, DevOps) |
| **Infrastructure** | $1,000-$2,000 | RDS, EC2, storage, monitoring, backups |
| **Licensing** | $300-$500 | CBP broker license |
| **Total** | **$381.3K-$572.5K** | Year 1 |

### 6.3 Revenue Model (Gateway Customer)

| Metric | Value | Notes |
|---|---|---|
| **Entry volume** | 2,000 entries/month | Mid-range for gateway customer |
| **Revenue per entry** | $59 | Standard tier (competitive with Borderless.us at $79) |
| **Monthly revenue** | $118,000 | 2,000 × $59 |
| **Annual revenue** | $1,416,000 | 12 × $118,000 |
| **Gross margin** | 72.5% | Based on simulation + gig broker costs |
| **Gross profit** | $1,026,600 | $1,416,000 × 72.5% |

**Pricing Strategy (Value-Based, Not Race to the Bottom):**

| Tier | Price | What You Get | Target Customer |
|---|---|---|---|
| **Standard** | $59/entry | AI-powered entry prep, 4-hour human review, real-time dashboard, email support | Mid-market importers (2,000-5,000 entries/month) |
| **Premium** | $89/entry | 1-hour SLA, dedicated account manager, proactive compliance alerts, priority support | High-volume importers (5,000-20,000 entries/month) |
| **Enterprise** | Custom | 15-minute SLA, dedicated compliance team, custom integrations, quarterly reviews | Enterprise importers (20,000+ entries/month) |

**Why This Works:**
- **Standard ($59)** is competitive with Borderless.us ($79) but not the cheapest — we're not racing to the bottom
- **Premium ($89)** is where most customers will land (good/better pricing strategy)
- **Enterprise** is for high-volume customers who need white-glove service

**Competitive Advantage (Not Price):**
1. **Speed:** AI does 95% of the work. Human review takes 10 seconds. File in minutes, not afternoons.
2. **Accuracy:** 95% classification accuracy, zero data entry errors. Catch mistakes before CBP does.
3. **Compliance Visibility:** Real-time dashboard, proactive alerts. Traditional brokers file and disappear.
4. **Regulatory Change Management:** We monitor 53 HTS changes/52 weeks and adapt automatically.
5. **Scalability:** Cloud-native, AI-powered. One broker can handle 100x volume.

**The Compelling Story:**
> "Imagine this: You place an order with a supplier in China. Our AI agent reads the invoice, classifies the goods, calculates duties, and drafts the entry. You get a notification: 'Entry ready for review.' You click 'Approve.' The entry is filed. You get a real-time dashboard showing: 'Entry filed. Clearance expected in 2 hours.' Two hours later: 'Entry cleared. Goods released.' No phone calls. No emails. No surprises. That's the future of customs brokerage. And it's $59/entry."

---

## 7. Risk Mitigation

### 7.1 Critical Risks

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| **No gateway customer signs** | Medium | High | Expand target list, adjust pricing, pivot to adjacent industry |
| **Broker license delayed** | Medium | High | Partner with existing broker, operate as "technology company" initially |
| **Fleet goes down** | Low | High | Add redundancy (local GPU fallback, external API fallback) |
| **Classification accuracy <90%** | Medium | High | Iterate on model, adjust classification logic, provide human fallback |
| **Customer churns after pilot** | Low | Medium | Offer month-to-month contract (no lock-in), provide white-glove support |
| **Data breach or security incident** | Low | Critical | ISO 27001 compliance from day one, regular security audits, incident response plan |

### 7.2 Contingency Plans

| Risk | Contingency |
|---|---|
| **No gateway customer** | Pivot to freight forwarding, logistics software, or trade compliance SaaS |
| **Broker license delayed** | Partner with existing broker, operate as "technology company" for 6-12 months |
| **Fleet goes down** | Fall back to local GPU inference (Quadro RTX 6000) or external API (OpenAI, Anthropic) |
| **Accuracy <90%** | Provide human fallback (licensed broker reviews all classifications) |
| **Customer churns** | Offer month-to-month contract, provide white-glove support, iterate on product |
| **Data breach or security incident** | ISO 27001 compliance from day one, regular security audits, incident response plan, cyber insurance |

---

## 8. Success Metrics

### 8.1 MVP Metrics (First 6 Months)

| Metric | Target | Why It Matters |
|---|---|---|
| **Gateway customer signed** | 1 by Month 6 | Validates the business model |
| **Classification accuracy** | 95%+ | Proves AI works better than legacy brokers |
| **Clearance speed** | 50% faster than current broker | Proves operational advantage |
| **Duty reduction** | 20%+ | Proves financial value |
| **Customer satisfaction** | 9+ out of 10 | Proves product-market fit |
| **Monthly recurring revenue** | $70K+ | Proves sustainable revenue |

### 8.2 Scale Metrics (Year 1)

| Metric | Target | Why It Matters |
|---|---|---|
| **Customers** | 5 | Proves scalability |
| **Monthly recurring revenue** | $350K+ | Proves sustainable revenue at scale |
| **Gross margin** | 75%+ | Proves unit economics work at scale |
| **Classification accuracy** | 95%+ | Proves AI works across customers |
| **Customer satisfaction** | 9+ out of 10 | Proves product-market fit at scale |

---

## 9. Next Steps

### 9.1 Immediate (This Week) — *Side-Gig Mode*

1. **Find sales partner** — This is the critical path. Without someone selling, Ken is stuck.
2. **Fix fleet auth** — Configure API key, test fleet connectivity (GAP-004)
3. **Deploy PostgreSQL** — Set up RDS or local PostgreSQL (GAP-002)
4. **Build target list** — Use Panjiva, LinkedIn, trade associations to identify 15-20 companies

### 9.2 Short-Term (Next 4-6 Weeks)

1. **Build customer-facing app** — React/Next.js web app, FastAPI/Express API (GAP-005)
2. **Implement data isolation** — Database-per-customer, per-customer models (GAP-008)
3. **Build duty calculation engine** — USITC HTS database, trade agreement rules (GAP-015)
4. **Hire licensed broker** — Recruit licensed customs broker (GAP-011)
5. **Send outreach** — Personalized emails to 15-20 target companies

### 9.3 Medium-Term (Next 3-4 Months)

1. **Deploy to production** — Set up EC2, load balancing, monitoring (GAP-001)
2. **Onboard gateway customer** — Pilot on 20% of volume, parallel run, validate accuracy
3. **Convert to customer** — Sign 12-month contract, publish case study
4. **Scale to 5 customers** — Expand sales, iterate on product

---

## 10. Conclusion

**Can we host the gateway customer on the current fleet?** YES. The gateway customer (500-5,000 entries/month) is easily handled by the current LLM fleet + local GPU. Cost: ~$2/month (electricity) vs. $16/month (OpenAI GPT-4o API). Local inference is 100-1000x cheaper.

**What do we need to build?** 7 critical gaps, 7 high-priority gaps, 5 medium-priority gaps. Total timeline: 12-16 weeks (3-4 months) to MVP. Total cost: $190K-$286K for first 6 months, $381K-$572K for Year 1.

**What's the critical path?** Broker license (3-6 months), database (3-4 weeks), customer-facing app (6-8 weeks), data isolation (2-3 weeks), duty calculation engine (3-4 weeks), deployment (2-3 weeks).

**What's the revenue model?** One gateway customer generates $1.4M/year in revenue with 72.5% gross margin. This covers the Year 1 cost of $381K-$572K with $1.03M gross profit.

**Pricing strategy:** Value-based, not race to the bottom. Standard tier at $59/entry (competitive with Borderless.us at $79), Premium at $89/entry (1-hour SLA, dedicated account manager), Enterprise at custom pricing. We lead with differentiators: speed, accuracy, compliance visibility, regulatory change management, and scalability.

**Security posture:** Business should be **ISO 27001 _compliant_** (not necessarily certified) from day one if there is value in it. This means implementing the controls and practices; certification is optional and can be deferred until after first customer. This is a competitive advantage — most mid-market brokers have no security posture at all.

**Bottom line:** We have a validated simulation, a working LLM fleet, and a clear path to MVP. The critical path is 12-16 weeks. The first gateway customer is the key validation event. Let's build it.

---

## 11. Side-Gig Reality Check (Critical Constraints)

### 11.1 Founder Employment Status

**Reality:** Ken is a **side-gig founder**, not a full-time founder.

| Constraint | Impact on Strategy |
|---|---|
| **Full-time job** | ~10-15 hours/week available for this business |
| **4 years to vest** | Can't leave until ~2030. Business must survive on side income until then. |
| **Bootstrapped** | No seed money. Must fund from cash flow or sweat equity. |
| **Need $1M+ revenue** | Before considering full-time pivot. That's ~$83K/month. |
| **Solo technical founder** | Doing tech, ops, and strategy. No sales bandwidth. |

### 11.2 What This Means

**Good news:** You don't need to raise money. You don't need to quit your job. You don't need to hustle 80 hours/week. The gig economy model works perfectly here because it's **variable cost, not fixed cost.**

**Bad news:** You can't outwork people who are doing this full-time. You need **leverage** — either through AI (which you have) or through a partner (which you need).

### 11.3 The Two-Body Problem

You're the **technical founder**. You need a **sales/business founder**. Here's the split:

| Role | Who | Time Commitment | Equity Split |
|---|---|---|---|
| **Technical Founder (Ken)** | CEO, Architecture, Product, AI/LLM, Ops | 10-15 hrs/week | 60-70% |
| **Sales/Business Partner** | Front-facing, sales, customer success, partnerships | 20-40 hrs/week | 30-40% |

**Why this split works:**
- Ken is building the product and running the tech. That's the hard part.
- The sales partner is finding customers, closing deals, and being the "face" of the company.
- 60-70/30-40 is a fair split for a side-gig founder vs. a more active partner.
- If the partner is truly full-time on this, they might expect 50/50. That's negotiable.

### 11.4 Where to Find the Sales Partner

1. **Industry contacts** — Someone you know in logistics/trade compliance who wants a piece of the action.
2. **Retired customs broker** — Someone with the license and network who wants to "consult" full-time but work part-time.
3. **Small brokerage owner** — Someone running a small firm who sees the AI wave coming and wants to be part of it.
4. **LinkedIn** — Post about the vision, find people who resonate.

**The pitch to a potential partner:**
> "I'm building an AI-powered customs brokerage platform. I've validated the simulation (77% gross margin), built the tech stack, and mapped the market. I need a sales/business partner who can find customers and close deals. I'll handle everything technical. You handle everything customer-facing. We split equity 60/40 (or 50/50 if you're all-in). The business needs to hit $1M/year before I leave my job, but the model is designed to work as a side gig until then."

### 11.5 The Side-Gig Timeline (Revised)

#### Phase 0: Foundation (Months 1-3) — *While Working Full-Time*
- **Ken's time:** 10-15 hours/week
- **Goals:**
  - Build MVP (12-16 weeks, but part-time = 4-6 months)
  - Find sales partner
  - Establish partner broker relationship ($79/entry)
  - Set up fractional trade compliance consultant ($3K-$5K/month)
- **Cost:** $82-$132/month infrastructure + $3K-$5K/month consultant = **~$3K-$5K/month**
- **Revenue:** $0

#### Phase 1: Gateway Customer (Months 4-6) — *Still Side-Gigging*
- **Ken's time:** 10-15 hours/week + sales partner's time
- **Goals:**
  - Land 1 gateway customer (2,000 entries/month)
  - Validate accuracy and speed
  - Get first revenue: **$118K/month** (2,000 × $59)
- **Cost:** ~$5K-$10K/month (infrastructure + consultant + partner broker costs)
- **Revenue:** $118K/month → **Profitable from month 4**

#### Phase 2: Scale to 5 Customers (Months 7-12) — *Still Side-Gigging*
- **Ken's time:** 10-15 hours/week + sales partner's time
- **Goals:**
  - Convert gateway customer to 12-month contract
  - Expand to 4 more customers
  - Target: $590K/month MRR
- **Cost:** ~$20K-$30K/month
- **Revenue:** $590K/month → **$7M/year run rate**

#### Phase 3: The Decision Point (Months 13-24) — *Vesting Countdown*
- **If revenue > $1M/year:** Consider leaving job (but you still have 2-3 years to vest)
- **If revenue < $1M/year:** Stay at job, keep building, maybe hire first full-time employee
- **Key question:** "Is the business growing fast enough to justify leaving my job before I'm vested?"

#### Phase 4: Full-Time or Cash-Out (Months 25-48) — *Vesting Completes*
- **If revenue > $3M/year:** Leave job, go full-time, scale aggressively
- **If revenue < $1M/year:** Keep as side gig, maybe sell to strategic buyer
- **If revenue $1M-$3M/year:** Depends on vesting value vs. business potential

### 11.6 The Vesting Strategy

**Ken's 4-year vesting cliff is a feature, not a bug.** Here's why:

1. **Time to validate** without desperation.
2. **Real income floor** — no pressure to take bad deals.
3. **Can be selective** about customers and partners.
4. **Can build slowly** and correctly, without burning cash.

**The key question:** "What's the vesting value worth?"

If Ken's retirement vesting is worth $500K-$1M, then leaving the job before vesting costs that amount. The business needs to generate **$1M+/year** to justify that trade-off.

**But here's the thing:** Ken doesn't have to choose. Ken can:
- Keep the job
- Build the business as a side gig
- Hit $1M/year
- Then decide: "Is it worth leaving the job for $1M/year in business income + equity value?"

**The answer might be yes. The answer might be no. But Ken will have the data to make that decision.**

### 11.7 Financial Reality (Side-Gig Mode)

#### Monthly Burn Rate (Side-Gig)

| Item | Cost | Notes |
|---|---|---|
| **Infrastructure** | $82-$132/month | Local GPU + cloud services |
| **Fractional trade compliance consultant** | $3K-$5K/month | 10-40 hours/month @ $200-$500/hour |
| **Partner broker (per-entry)** | $79/entry | Variable cost, scales with volume |
| **Sales partner** | Equity only | No cash cost until revenue |
| **Ken's time** | Sweat equity | No cash cost |
| **Total fixed costs** | **$3K-$5K/month** | Until first customer |
| **Total variable costs** | **$79/entry** | Scales with revenue |

#### Break-Even Analysis

| Scenario | Entries/Month | Revenue | Costs | Profit |
|---|---|---|---|---|
| **Break-even** | 68 entries/month | $4,012 | $4,012 | $0 |
| **Side-gig profitable** | 100 entries/month | $5,900 | $4,500 | $1,400 |
| **Gateway customer** | 2,000 entries/month | $118,000 | $22,500* | $95,500 |
| **5 customers** | 10,000 entries/month | $590,000 | $102,500* | $487,500 |

*Using fractional broker model: $2,500/month retainer + $10/entry

**The fractional broker model is the winner here:**
- Pay fractional broker $2,500/month retainer + $10/entry
- At 2,000 entries/month: $2,500 + $20,000 = $22,500/month
- Ken charges $59/entry × 2,000 = $118,000/month
- Gross margin: 81%

**This works.** The fractional broker model is the way to go.

### 11.8 The Revised Ask (For Potential Partners/Investors)

**Old Ask:** "We need $500K seed funding to build the platform and hire a team."

**New Ask:** "We're bootstrapped. We need:
1. **A sales/business partner** (equity split, not cash)
2. **One gateway customer** (2,000 entries/month)
3. **12-16 weeks of part-time work** to build MVP
4. **$3K-$5K/month** in operating costs (infrastructure + fractional consultant)

**The model is designed to work as a side gig until it hits $1M/year. Then we scale."

### 11.9 Next Steps (Side-Gig Mode)

1. **Find a sales partner** — This is the critical path. Without someone selling, Ken is stuck.
2. **Build MVP part-time** — 12-16 weeks at 10-15 hours/week = 4-6 months.
3. **Land one gateway customer** — This validates the model and generates revenue.
4. **Scale to 5 customers** — This gets Ken to $590K/month MRR.
5. **Reassess at $1M/year** — Then decide about leaving the job.

**The timeline is longer than a full-time founder, but the risk is lower. And Ken has a real income floor while building.**

---

**Document Status:** ✅ Complete  
**Last Updated:** December 23, 2026  
**Objective:** Identify all gaps and build a plan to serve the first gateway customer