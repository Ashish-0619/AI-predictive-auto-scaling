# Kelp Insight Engine

> **The Expert Layer for Private Equity Due Diligence**

An AI-powered intelligence platform that transforms raw financial data into actionable, context-aware investment insights—surfacing the red flags and green flags that spreadsheets miss.

---

## 📌 What?

**Kelp Insight Engine** is an on-demand intelligence system that augments PE deal teams with expert-level analysis at machine speed.

| Capability | Description |
|------------|-------------|
| **Red Flag Detection** | Automatically identifies hidden risks: earnings quality issues, customer concentration, deferred capex liabilities, governance weaknesses |
| **Green Flag Surfacing** | Highlights undervalued strengths: superior unit economics, operating leverage, consolidation potential, defensible market positions |
| **Sector-Normalized Benchmarking** | Goes beyond peer tables to contextualize *why* a metric differs—not just *that* it differs |
| **Natural Language Queries** | Ask questions like *"What's the quality of this company's EBITDA vs. peers?"* and receive structured, sourced analysis |

**The Core Insight:** Raw data shows *gaps*. The Expert Layer explains *what those gaps mean*.

---

## 🎯 Why?

### The Market Reality

| Trend | Implication |
|-------|-------------|
| **Deal volume explosion** | Firms review 100+ targets to close 1 deal—speed is a competitive weapon |
| **Data overload** | More alternative data sources than ever, but synthesis remains manual |
| **Compressed timelines** | Competitive auctions leave days, not weeks, for diligence |
| **Rising asset prices** | Overpaying is costly; identifying hidden risk or hidden value is the margin |

### The Gap in Existing Tools

Platforms like **PitchBook**, **Preqin**, and **AlphaSense** excel at:
- ✅ Data coverage and aggregation
- ✅ Peer identification and financial tables
- ✅ News and document search

But they stop short of:
- ❌ **Structured judgment** on what the data *means*
- ❌ **Context-aware risk/opportunity flags** behind the numbers
- ❌ **Sector-normalized interpretation** that adjusts for industry-specific patterns

> **This is the white space.** PE firms are willing to pay for better insight layers on top of existing data infrastructure—a complementary tool, not a replacement.

---

## 💡 Innovation

### Beyond the Peer Table: The Expert Interpretation Layer

While traditional tools show a company's metrics against peers, Kelp's **Expert Layer** delivers the *why* behind the variance.

#### Red Flags — Risks Hidden in Plain Sight

| Pattern | What the Table Shows | What the Expert Surfaces |
|---------|---------------------|--------------------------|
| **Quality of Earnings Trap** | EBITDA 20% above peer median | Aggressive revenue recognition; R&D capitalized that peers expense—real cash earnings are below median |
| **Concentration Time Bomb** | Revenue growth 2× peer average | 80% of growth from a single customer whose contract is currently out to tender |
| **Deferred Capex Liability** | EBITDA margin 500 bps above peers | No equipment upgrades in 10 years—$40M capex cliff in next 24 months |
| **Governance Blindspot** | Clean financials, strong growth | Related-party transactions with founder entities; audit committee lacks independence |

#### Green Flags — Hidden Strengths That Justify a Premium

| Pattern | What the Table Shows | What the Expert Surfaces |
|---------|---------------------|--------------------------|
| **Operating Leverage Setup** | Margins 300 bps *below* peer median | Company "over-hired" for scale-up phase; at $50M revenue, margins flip to peer-leading |
| **Consolidation Pole Position** | Mid-pack revenue ranking | Only player with infrastructure to service enterprise contracts in a fragmented market—natural acquirer |
| **Superior Unit Economics** | Average total profit | LTV/CAC ratio 50% better than peers; customer acquisition engine is dramatically more efficient |
| **Regulatory Moat** | Standard compliance metrics | Only player with full FDA clearance for emerging use case—18-month head start |

### The Compounding Advantage

| Benefit | Impact |
|---------|--------|
| **Reduce overpayment risk** | Systematically surface weak unit economics, fragile competitive positions, governance gaps |
| **Win competitive processes** | Faster, more consistent benchmarking when days matter |
| **Easier adoption** | Positions as the "insight layer" on top of existing platforms—complements rather than replaces |

---

## 🔧 Feasibility & Approach

### Architecture Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER INTERFACE                          │
│            Natural Language Queries + Dashboard                 │
└─────────────────────────────────────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│                    INTELLIGENCE LAYER                           │
│     ┌─────────────┐    ┌─────────────┐    ┌─────────────┐      │
│     │   Query     │    │    RAG      │    │   Expert    │      │
│     │  Routing    │───▶│  Retrieval  │───▶│  Synthesis  │      │
│     │   Agent     │    │   Engine    │    │    LLM      │      │
│     └─────────────┘    └─────────────┘    └─────────────┘      │
└─────────────────────────────────────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│                        DATA LAYER                               │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │   Vector     │  │  Structured  │  │   External   │          │
│  │   Store      │  │   Data Lake  │  │     APIs     │          │
│  │  (Embeddings)│  │   (Schema)   │  │  (Real-time) │          │
│  └──────────────┘  └──────────────┘  └──────────────┘          │
└─────────────────────────────────────────────────────────────────┘
```

---

### Layer 1: Data Foundation

**Challenge:** "Garbage in, garbage out"—insight quality depends on data quality.

| Component | Implementation |
|-----------|----------------|
| **Ingestion Pipeline** | Web scraping APIs, document parsing (PDF, Excel, presentations), CRM/deal room connectors |
| **Standardization** | Map all entities to common taxonomies (GICS for sectors, LEI for entities) ensuring apples-to-apples comparison |
| **Enrichment** | Link company records to alternative data: reviews, LinkedIn signals, patent filings, regulatory submissions |
| **Anonymization** | Sector benchmarks built from aggregated, anonymized data—client confidentiality preserved |

**Key Technologies:**
- Apache Airflow for orchestration
- dbt for transformation
- Snowflake/BigQuery as analytical warehouse
- S3/GCS for raw document storage

---

### Layer 2: Intelligence Engine (RAG + Agentic Workflows)

The system does **not** rely on LLM's static training data. Instead, it retrieves real-time, verified context for every query.

#### RAG Pipeline Flow

```
User Query: "What's the quality of this company's EBITDA relative to peers?"
     │
     ▼
┌────────────────────────────────────────────────────────────┐
│ 1. EMBED: Convert query to vector embedding               │
└────────────────────────────────────────────────────────────┘
     │
     ▼
┌────────────────────────────────────────────────────────────┐
│ 2. RETRIEVE: Find top-k relevant chunks from vector DB    │
│    - Company financials (standardized)                    │
│    - Peer group financials                                │
│    - Audit notes and MD&A sections                        │
│    - Industry-specific quality adjustments                │
└────────────────────────────────────────────────────────────┘
     │
     ▼
┌────────────────────────────────────────────────────────────┐
│ 3. AUGMENT: Inject retrieved context into prompt          │
└────────────────────────────────────────────────────────────┘
     │
     ▼
┌────────────────────────────────────────────────────────────┐
│ 4. GENERATE: LLM synthesizes expert-level response        │
│    with citations to source documents                     │
└────────────────────────────────────────────────────────────┘
```

#### Agentic Workflow for Complex Analysis

For multi-step analysis (e.g., "Full due diligence summary with red/green flags"), the system employs an **agent orchestrator**:

```python
# Conceptual agent workflow
class DueDiligenceAgent:
    def analyze(self, target_company):
        # Step 1: Identify peer group
        peers = self.peer_selection_agent.find_peers(target_company)
        
        # Step 2: Parallel analysis tracks
        financials = self.financial_agent.analyze(target_company, peers)
        operations = self.operations_agent.analyze(target_company, peers)
        governance = self.governance_agent.analyze(target_company)
        market = self.market_agent.analyze(target_company.sector)
        
        # Step 3: Synthesize flags
        red_flags = self.risk_agent.identify_risks(financials, operations, governance)
        green_flags = self.opportunity_agent.identify_strengths(financials, market)
        
        # Step 4: Generate structured report
        return self.synthesis_agent.compile(red_flags, green_flags, citations)
```

**Key Technologies:**
- OpenAI GPT-4 / Anthropic Claude for synthesis
- Pinecone / Weaviate for vector storage
- LangChain / LlamaIndex for RAG orchestration
- Custom prompt engineering for PE domain expertise

---

### Layer 3: Sector Normalization Engine

**The differentiator:** Metrics mean different things in different industries.

| Metric | SaaS Interpretation | Manufacturing Interpretation |
|--------|---------------------|------------------------------|
| 30% Gross Margin | 🔴 Weak (peer avg: 70%) | 🟢 Strong (peer avg: 25%) |
| 1.5× Revenue Multiple | 🔴 Distressed | 🟢 Fair value |
| 120% Net Revenue Retention | 🟢 Strong expansion | N/A |
| 90% Capacity Utilization | N/A | 🟡 Near ceiling, capex needed |

The engine maintains **sector-specific scoring models** that adjust flag thresholds based on:
- Industry peer medians (dynamic, refreshed quarterly)
- Business model archetypes (asset-light vs. asset-heavy)
- Growth stage normalization (early-stage vs. mature)

---

### Deployment Approach

| Phase | Timeline | Deliverables |
|-------|----------|--------------|
| **Phase 1: Foundation** | Weeks 1-6 | Data lake, ingestion pipelines, initial peer group matching |
| **Phase 2: Core RAG** | Weeks 7-12 | Vector store, basic Q&A, financial comparison engine |
| **Phase 3: Expert Layer** | Weeks 13-18 | Red/green flag detection, agentic workflows, sector normalization |
| **Phase 4: Scale** | Weeks 19-24 | Multi-tenant architecture, enterprise security, API access |

---

## 🚀 Summary

| Dimension | Kelp Insight Engine |
|-----------|---------------------|
| **What** | AI-powered expert analysis layer for PE due diligence |
| **Why** | Existing tools stop at data; firms need structured judgment to win deals and avoid mistakes |
| **Innovation** | Sector-normalized red/green flag detection that surfaces what spreadsheets miss |
| **Feasibility** | RAG + agentic AI architecture, proven tech stack, phased 24-week delivery |

---

**The bottom line:** In a world drowning in data, the firms that win are those that can synthesize faster and deeper. Kelp Insight Engine is the expert co-pilot that makes that possible.
