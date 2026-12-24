# Backend Architecture: QF-Derived Learning Flywheel

**Project:** Customs-as-a-Service AI Brokerage  
**Date:** December 23, 2026  
**Source Model:** QubitForge (QF) cognitive knowledge system

---

## Executive Summary

QubitForge is a proven learning flywheel: episodic thoughts feed generalized cognitive patterns through consolidation, with confidence decay, reinforcement, and semantic search. This document maps QF's architecture directly onto the customs brokerage domain, identifies what to keep, what to trim, and what to add — producing a focused backend that inherits QF's learning mechanics without QF's overhead.

---

## 1. QubitForge Architecture (Source Model)

### 1.1 Core Data Model

| QF Concept | Table | Purpose |
|---|---|---|
| **Thoughts** | `thoughts` | Episodic observations, session outputs, raw captures |
| **Cognitive Patterns** | `cognitive_patterns` | Generalized mental models, heuristics, decision frameworks |
| **Pattern Relationships** | `pattern_relationships` | Semantic links between patterns (`applies_with`, etc.) |
| **Skills** | `skills` | Incubated workflows with renderers |
| **Workflow Chains** | `workflow_chains` | Multi-step procedure graphs |

### 1.2 Learning Mechanics

| Mechanism | How It Works | QF Implementation |
|---|---|---|
| **Capture** | New observations enter as thoughts with embeddings | `capture_thought` → PostgreSQL + pgvector |
| **Consolidation** | Nightly autonomous tasks merge, archive, discover | `src/consolidation/tasks.ts` — 11 tasks |
| **Confidence Decay** | Ebbinghaus curve — patterns lose confidence without reinforcement | `halfLife = 30 * (1 + reinforcements * 0.5)` |
| **Reinforcement** | Validated patterns get confidence boost | `reinforce_pattern()` SQL function |
| **Semantic Search** | Cosine similarity on embeddings (nomic-embed-text, 768-dim) | `match_patterns()` with HNSW index |
| **Association Discovery** | Find unlinked but semantically similar patterns | `discoverAssociations` — threshold 0.75 |
| **Redundancy Compression** | Merge near-duplicate thoughts | `compressRedundantThoughts` — threshold 0.92 |
| **Stale Archival** | Archive patterns below confidence floor (0.1) | `archiveStalePatterns` |
| **Credit Assignment** | Attribute retrieval outcomes back to patterns | `runCreditAssignment` — utility stats |

### 1.3 Fence Model (Data Governance)

| Fence | Capture | Retrieval | Use Case |
|---|---|---|---|
| **personal** | Full access | Full access | Personal project, no restrictions |
| **work** | Generalized only | Full access | Work sessions — strip PII, proprietary data |
| **customer** | Blocked | Read-only | Customer data — no leakage |

### 1.4 Consolidation Tasks (QF's 11 Nightly Jobs)

1. `discoverAssociations` — find similar patterns, create relationships
2. `compressRedundantThoughts` — merge near-duplicates (0.92 threshold)
3. `archiveStalePatterns` — move decayed patterns to archival tier
4. `refreshContextFreshness` — bulk-update freshness scalar (7-day half-life)
5. `identifyOverComplexPatterns` — flag patterns for simplification
6. `reEnrichPendingThoughts` — retry metadata extraction on failures
7. `detectModelDrift` — surface patterns touched across Claude generations
8. `detectSupersessionAnomalies` — find cycles, dangling redirects, deep chains
9. `pruneRetrievalTelemetry` — age out old telemetry events
10. `assignCredit` — attribute retrieval outcomes to patterns
11. `generateReport` — create summary thought of consolidation run

---

## 2. Direct Mapping: QF → Customs Brokerage

### 2.1 Data Model Translation

| QF Concept | Brokerage Equivalent | Table Name | Key Fields |
|---|---|---|---|
| **Thoughts** | Trade Entries | `trade_entries` | entry_id, customer_id, hts_code, description, origin_country, value, duty_paid, timestamp |
| **Cognitive Patterns** | Classification Patterns | `classification_patterns` | pattern_id, name, hts_code, category, description, embedding, confidence, reinforcements |
| **Pattern Relationships** | Trade Pattern Links | `trade_pattern_links` | source_id, target_id, rel_type, notes |
| **Skills** | Filing Workflows | `filing_workflows` | workflow_id, name, steps, trigger_conditions |
| **Workflow Chains** | Compliance Chains | `compliance_chains` | chain_id, steps, dependencies |

### 2.2 Learning Mechanics Translation

| QF Mechanism | Brokerage Equivalent | How It Maps |
|---|---|---|
| **Capture** | Entry Ingestion | New trade entry → embed description → store in `trade_entries` |
| **Consolidation** | Pattern Extraction | Nightly job extracts classification patterns from entries |
| **Confidence Decay** | HTS Code Relevance Decay | Patterns lose confidence if not used/validated in 30+ days |
| **Reinforcement** | Classification Validation | When a pattern correctly predicts HTS → boost confidence |
| **Semantic Search** | Similar Entry Lookup | "Find entries similar to this stainless steel bolt" → cosine similarity |
| **Association Discovery** | Trade Pattern Discovery | Find related HTS codes, similar products, common origins |
| **Redundancy Compression** | Duplicate Entry Merge | Merge near-identical entries (same SKU, same origin) |
| **Stale Archival** | Obsolete HTS Archival | Archive patterns for HTS codes no longer used |
| **Credit Assignment** | Accuracy Attribution | Track which patterns led to correct classifications |

### 2.3 Fence Model Translation

| QF Fence | Brokerage Equivalent | Implementation |
|---|---|---|
| **personal** | **Tenant Mode** | Full access to customer's own data, no restrictions |
| **work** | **Generalized Mode** | Strip customer identifiers, keep only classification patterns |
| **customer** | **Isolated Mode** | Customer data never leaves tenant boundary, no cross-customer access |

**Critical Difference:** QF's fence controls *what gets captured*. In brokerage, the fence controls *what gets learned from*. Tenant isolation is structural (separate DB per customer), not just a capture filter.

---

## 3. What to Keep (QF's Proven Mechanics)

### 3.1 Core Learning Loop ✅ KEEP

```
Entry → Embed → Store → Consolidate → Pattern → Reinforce → Search
```

This loop works. It's the heart of QF and the heart of the brokerage flywheel.

### 3.2 Confidence Decay ✅ KEEP (Tune Parameters)

- **QF default:** 30-day half-life, reinforcement multiplier 0.5
- **Brokerage adjustment:** 60-day half-life (HTS codes change less frequently than thoughts)
- **Why:** Classification patterns should decay slower than episodic thoughts

### 3.3 Semantic Search ✅ KEEP

- **QF:** nomic-embed-text (768-dim), HNSW index, cosine similarity
- **Brokerage:** Same embedder, same index. Add HTS code as metadata filter.

### 3.4 Association Discovery ✅ KEEP (Rename)

- **QF:** `discoverAssociations` — find similar patterns
- **Brokerage:** `discoverTradeAssociations` — find related HTS codes, similar products, common trade lanes

### 3.5 Consolidation Runner ✅ KEEP (Trim Tasks)

- **QF:** 11 nightly tasks
- **Brokerage:** Keep 6-7 core tasks, trim the rest

---

## 4. What to Trim (QF Overhead Not Needed)

### 4.1 Remove These QF Tasks ❌ TRIM

| QF Task | Why Remove |
|---|---|
| `detectModelDrift` | Brokerage doesn't have "Claude generations" — single model |
| `detectSupersessionAnomalies` | No supersession graph in brokerage (patterns don't get rewritten) |
| `refreshContextFreshness` | QF-specific 7-day scalar, not relevant |
| `identifyOverComplexPatterns` | QF-specific complexity scoring, not relevant |
| `reEnrichPendingThoughts` | Brokerage entries don't fail metadata extraction the same way |

### 4.2 Keep These QF Tasks ✅ RETAIN

| QF Task | Brokerage Name | Purpose |
|---|---|---|
| `discoverAssociations` | `discoverTradeAssociations` | Find related HTS codes, products |
| `compressRedundantThoughts` | `mergeDuplicateEntries` | Merge near-identical trade entries |
| `archiveStalePatterns` | `archiveObsoleteHTS` | Archive unused classification patterns |
| `pruneRetrievalTelemetry` | `pruneEntryTelemetry` | Age out old search/query logs |
| `assignCredit` | `attributeClassificationAccuracy` | Track which patterns led to correct HTS |

### 4.3 Add These Brokerage-Specific Tasks ➕ NEW

| New Task | Purpose |
|---|---|
| `extractClassificationPatterns` | Nightly job: extract patterns from new entries |
| `validateClassifications` | Check predictions against actual filings |
| `monitorHTSChanges` | Poll Federal Register for HTS code updates |
| `detectTradeAnomalies` | Flag unusual entry patterns (fraud detection) |

---

## 5. Trimmed Brokerage Backend Architecture

### 5.1 Core Tables

```sql
-- Tenant-isolated trade entries (Layer 1)
CREATE TABLE trade_entries (
    entry_id UUID PRIMARY KEY,
    customer_id UUID NOT NULL,  -- Tenant boundary
    hts_code VARCHAR(20),
    description TEXT,
    embedding VECTOR(768),
    origin_country VARCHAR(2),
    declared_value DECIMAL(12,2),
    duty_paid DECIMAL(10,2),
    filing_date TIMESTAMP,
    status VARCHAR(20),  -- pending, filed, cleared, flagged
    created_at TIMESTAMP DEFAULT now()
);

-- Global classification patterns (Layer 2, generalized)
CREATE TABLE classification_patterns (
    pattern_id UUID PRIMARY KEY,
    name TEXT NOT NULL,
    hts_code VARCHAR(20),
    category VARCHAR(50),  -- 'fasteners', 'electronics', 'textiles', etc.
    description TEXT,
    embedding VECTOR(768),
    confidence FLOAT DEFAULT 0.5,
    reinforcements INT DEFAULT 0,
    last_reinforced TIMESTAMP,
    active BOOLEAN DEFAULT true,
    created_at TIMESTAMP DEFAULT now()
);

-- Pattern relationships (global)
CREATE TABLE trade_pattern_links (
    source_id UUID REFERENCES classification_patterns,
    target_id UUID REFERENCES classification_patterns,
    rel_type VARCHAR(50),  -- 'similar_to', 'commonly_imported_with', 'alternative_hts'
    notes TEXT,
    created_at TIMESTAMP DEFAULT now()
);

-- Customer-specific overrides (tenant-isolated)
CREATE TABLE customer_patterns (
    customer_id UUID,
    pattern_id UUID REFERENCES classification_patterns,
    override_hts_code VARCHAR(20),
    override_notes TEXT,
    PRIMARY KEY (customer_id, pattern_id)
);
```

### 5.2 Consolidation Jobs (Trimmed)

```python
# Nightly consolidation (run at 03:00 UTC)

async def nightly_consolidation():
    # 1. Extract new patterns from yesterday's entries
    await extract_classification_patterns()
    
    # 2. Discover trade associations (similar HTS, common origins)
    await discover_trade_associations(threshold=0.75)
    
    # 3. Merge duplicate entries (same SKU, same origin, within 7 days)
    await merge_duplicate_entries(threshold=0.92)
    
    # 4. Archive obsolete HTS patterns (confidence < 0.1, not used in 90 days)
    await archive_obsolete_hts()
    
    # 5. Attribute classification accuracy (which patterns led to correct HTS?)
    await attribute_classification_accuracy()
    
    # 6. Prune old entry telemetry (90-day retention)
    await prune_entry_telemetry(retention_days=90)
    
    # 7. Monitor HTS changes (Federal Register poll)
    await monitor_hts_changes()
    
    # 8. Generate consolidation report
    await generate_report()
```

### 5.3 Learning Flywheel (Brokerage Version)

```
Trade Entry
    ↓
[Embed description] → Store in trade_entries (tenant-isolated)
    ↓
[Nightly: extract_classification_patterns]
    ↓
Classification Pattern (global, generalized)
    ↓
[Semantic search: "find similar entries"]
    ↓
[Reinforce: correct HTS → boost confidence]
    ↓
[Decay: unused patterns lose confidence over 60 days]
    ↓
[Archive: obsolete HTS codes → archival tier]
```

---

## 6. Tenant Isolation (Structural, Not Just a Fence)

### 6.1 Database-per-Customer

```
brokerage_db/
├── tenant_001/  # Customer A
│   ├── trade_entries
│   └── customer_patterns
├── tenant_002/  # Customer B
│   ├── trade_entries
│   └── customer_patterns
└── global/
    ├── classification_patterns
    └── trade_pattern_links
```

### 6.2 Query Routing

```python
def classify_entry(customer_id: UUID, description: str):
    # 1. Search tenant-specific patterns first
    tenant_patterns = search_tenant_patterns(customer_id, description)
    if tenant_patterns:
        return tenant_patterns[0]
    
    # 2. Fall back to global patterns
    global_patterns = search_global_patterns(description)
    if global_patterns:
        return global_patterns[0]
    
    # 3. No match — flag for human review
    return None
```

### 6.3 Pattern Extraction (Generalization)

```python
async def extract_classification_patterns():
    # Get yesterday's entries across ALL customers
    entries = get_entries_since(yesterday)
    
    # Extract patterns WITHOUT customer identifiers
    for entry in entries:
        pattern = extract_pattern(
            hts_code=entry.hts_code,
            description=entry.description,  # Generic description only
            origin_country=entry.origin_country
        )
        # Store in GLOBAL table (no customer_id)
        store_global_pattern(pattern)
```

---

## 7. Implementation Phases

### Phase 1: Tenant Isolation MVP (Weeks 1-4)

- ✅ Database-per-customer schema
- ✅ Trade entry ingestion (embed + store)
- ✅ Semantic search (within tenant)
- ✅ Manual pattern capture

### Phase 2: Generalized Learning (Weeks 5-8)

- ✅ Nightly consolidation job
- ✅ Pattern extraction from entries
- ✅ Global classification patterns table
- ✅ Confidence decay (60-day half-life)

### Phase 3: Network Effects (Weeks 9-12)

- ✅ Cross-customer pattern sharing (generalized only)
- ✅ Trade association discovery
- ✅ Accuracy attribution (credit assignment)
- ✅ HTS change monitoring

### Phase 4: Competitive Moat (Weeks 13+)

- ✅ Predictive tariff monitoring
- ✅ Duty drawback intelligence
- ✅ Anomaly detection (fraud)
- ✅ Customer-specific overrides

---

## 8. Key Differences from QF

| Aspect | QubitForge | Brokerage Backend |
|---|---|---|
| **Data Isolation** | Fence model (capture-time filter) | Structural (database-per-customer) |
| **Learning Speed** | Slow (personal knowledge, months) | Fast (trade data, days/weeks) |
| **Pattern Lifespan** | Long (mental models, years) | Medium (HTS codes, months/years) |
| **Consolidation** | Nightly, 11 tasks | Nightly, 8 tasks (trimmed) |
| **Embedder** | nomic-embed-text (local) | nomic-embed-text (local) |
| **Search** | Cosine similarity, 768-dim | Same + HTS code metadata filter |
| **Confidence Decay** | 30-day half-life | 60-day half-life |
| **Reinforcement** | Manual (user validates) | Automatic (correct HTS filing) |

---

## 9. What This Buys Us

1. **Proven Learning Loop** — QF's consolidation mechanics are battle-tested
2. **Tenant Isolation** — Structural, not just a filter (safer than QF's fence)
3. **Faster Learning** — Trade data validates patterns in days, not months
4. **Network Effects** — More customers → smarter global patterns → better accuracy
5. **Competitive Moat** — No incumbent has this architecture

---

## 10. Next Steps

1. **Validate the mapping** — Does this architecture actually solve the brokerage problem?
2. **Prototype Phase 1** — Build tenant isolation + semantic search MVP
3. **Test with real data** — Run on 3-5 pilot customers
4. **Measure accuracy** — Compare AI classifications vs. human broker baseline
5. **Iterate** — Tune consolidation parameters based on real performance

---

**Document Status:** ✅ Complete  
**Last Updated:** December 23, 2026  
**Source Model:** QubitForge (QF) cognitive knowledge system