# Service-as-Software Business Simulation

Agent-based economic simulation for testing Service-as-Software business models in freight brokerage and healthcare prior authorization.

## Overview

This repository contains a test economy where AI agents simulate:
- **Freight Brokerage** (LOADRUNNER): Shipper RFQs → AI quotes → Carrier matching → Load tracking

## Architecture

### Agent Roles

1. **Market Agents** - Generate transactions (RFQs, auth requests)
2. **Operator Agents** - Execute service workflows (quote, submit, track)
3. **External Agents** - Respond as counterparties (carriers, payers)
4. **Principal Engineer** - Audits all submissions, enforces quality standards, pushes back on assumptions
5. **Economic Simulator** - Tracks revenue, costs, margins, unit economics

### Skill Stack Integration

We use verified skill stacks from three leading AI coding platforms:

1. **Claude Code (Anthropic)** - Official skills from `anthropics/skills`
2. **OpenAI Codex** - Official plugins from `openai/plugins` and `openai/skills`
3. **Aider** - Community conventions from `Aider-AI/conventions`

All skills audited for security (no prompt injection, no data exfiltration, no malicious code patterns).

### LLM Fleet

Simulation uses the local GPU fleet at `http://10.11.12.175:4010`:
- Model routing via llm-router
- 5 models online (Qwen 3.8 27B 64k, etc.)
- Sub-agents spawned per transaction batch

## Project Structure

```
service-as-software-sim/
├── src/
│   ├── agents/           # Agent implementations
│   │   ├── market.py
│   │   ├── operator.py
│   │   ├── external.py
│   │   └── principal_engineer.py
│   ├── economy/          # Economic simulation engine
│   │   ├── transactions.py
│   │   ├── pricing.py
│   │   └── metrics.py
│   ├── skills/           # Verified skill stacks
│   │   ├── claude-code/
│   │   ├── codex/
│   │   └── aider/
│   └── fleet/            # LLM fleet integration
│       └── router.py
├── tests/                # Test suite
├── docs/                 # Documentation
└── simulations/          # Run configurations
```

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Run simulation
python -m src.main --scenario freight-brokerage --transactions 100

# Run with Principal Engineer audit
python -m src.main --scenario healthcare-prior-auth --audit
```

## Security Verification

All external skill sources scanned for:
- Prompt injection patterns
- Data exfiltration commands
- Malicious code execution
- Credential theft attempts

Scan results in `docs/security-audit.md`

## Business Model Testing

This simulation tests one Service-as-Software concept:

### LOADRUNNER (Freight Brokerage)
- AI-powered freight broker handling 80% of operations
- Target: $200-500/load, 15-25% gross margin
- Test economy: 1,000+ loads with realistic market dynamics

## Development

Built with:
- Python 3.11+
- Local GPU fleet for LLM inference
- GitHub Actions for CI/CD
- Verified skill stacks from leading AI coding platforms