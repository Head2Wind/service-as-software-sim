# DataTrust Simulation - Automated PII Detection and Anonymization

## Overview

DataTrust simulates an automated PII (Personally Identifiable Information) detection and anonymization system for ML training data. This addresses the market gap where companies cannot use customer data for ML due to privacy laws, and manual anonymization is slow and error-prone.

## Business Model

- **Revenue Model**: Per-GB processed ($0.10/GB) or $5K/month unlimited
- **Target Market**: ML/AI teams at healthcare, fintech, and e-commerce companies
- **Market Gap**: Privacy compliance blocking ML training data utilization

## Architecture

### AI Agents

1. **PII Detection Agent** (92% base accuracy)
   - Detects 8 PII types: name, SSN, email, phone, address, DOB, credit card, medical record
   - Uses probabilistic detection with confidence scoring

2. **Anonymization Agent** (95% base accuracy)
   - Applies 5 anonymization methods: masking, pseudonymization, generalization, synthetic generation, hashing
   - Selects optimal method based on PII type and context

3. **Compliance Validation Agent** (89% base accuracy)
   - Validates against 4 frameworks: GDPR, CCPA, HIPAA, PCI-DSS
   - Identifies violations requiring remediation

4. **Quality Assurance Agent** (91% base accuracy)
   - Evaluates data quality post-anonymization
   - Balances coverage and accuracy metrics

### Data Flow

```
Raw Data Batch
    ↓
PII Detection Agent → Detected PII Entities
    ↓
Anonymization Agent → Anonymized Data
    ↓
Compliance Validation Agent → Compliance Status
    ↓
Quality Assurance Agent → Quality Score
    ↓
Processed Training Data
```

## Key Metrics

### Simulation Outputs

- **PII Detection Accuracy**: Percentage of PII correctly identified
- **Anonymization Rate**: Percentage of detected PII successfully anonymized
- **Compliance Rate**: Percentage of batches passing compliance validation
- **Data Utilization Score**: Quality score indicating ML-ready data quality
- **Processing Speed**: GB processed per second
- **Compliance Violations Avoided**: Potential fines prevented ($10K per violation)

### Business Metrics

- **Revenue Calculation**: Based on data volume and pricing model
- **Cost Savings**: Potential fines avoided through automated compliance
- **Processing Efficiency**: Throughput and accuracy metrics

## Usage

### Running the Simulation

```bash
# Set environment
export PYTHONPATH=B:/repos/service-as-software-sim

# Run simulation
python src/economy/data_trust.py
```

### Command Line Options

```bash
python src/economy/data_trust.py --help
```

### Output

Results are saved to `simulations/data_trust_<timestamp>.json` with:
- Simulation metadata (timestamp, duration, batch count)
- PII statistics (detected, anonymized, rate)
- Compliance statistics (rate, violations avoided, fines)
- Quality statistics (average score, distribution)
- Agent performance metrics
- Business metrics (revenue, cost savings)
- Detailed batch results

## Testing

```bash
# Run all tests
python -m pytest tests/test_data_trust.py -v

# Run with coverage
python -m pytest tests/test_data_trust.py --cov=src.economy.data_trust
```

## Market Validation

### Problem Statement

Companies with valuable customer data cannot use it for ML training due to:
- Privacy regulations (GDPR, CCPA, HIPAA, PCI-DSS)
- Manual anonymization is slow and error-prone
- Risk of compliance violations and fines
- Data sitting idle, providing no business value

### Solution Value Proposition

- **Speed**: Automated processing vs. manual review
- **Accuracy**: 92-95% accuracy across detection and anonymization
- **Compliance**: Multi-framework validation prevents violations
- **Cost Efficiency**: $0.10/GB or $5K/month unlimited vs. potential $10K+ fines
- **Data Utilization**: Transform unusable data into ML-ready training sets

### Competitive Advantage

- Specialized focus on ML training data (not general anonymization)
- Multi-framework compliance validation
- Quality assurance for ML-specific requirements
- Scalable per-GB pricing model

## Technical Details

### PII Types Detected

1. **name** - Personal names
2. **ssn** - Social Security Numbers
3. **email** - Email addresses
4. **phone** - Phone numbers
5. **address** - Physical addresses
6. **dob** - Dates of birth
7. **credit_card** - Credit card numbers
8. **medical_record** - Medical record identifiers

### Anonymization Methods

1. **masking** - Replace with asterisks or placeholders
2. **pseudonymization** - Replace with pseudonyms
3. **generalization** - Reduce precision (e.g., age → age range)
4. **synthetic_generation** - Generate fake but realistic data
5. **hashing** - Cryptographic hashing with salt

### Compliance Frameworks

1. **GDPR** - EU General Data Protection Regulation
2. **CCPA** - California Consumer Privacy Act
3. **HIPAA** - Health Insurance Portability and Accountability Act
4. **PCI-DSS** - Payment Card Industry Data Security Standard

## Simulation Results

Example output from 25-batch simulation:

```
Processed 66.44 GB across 25 batches
Processing speed: 31,482 GB/sec

PII Statistics:
  Detected: 187
  Anonymized: 175
  Anonymization rate: 93.58%

Compliance Statistics:
  Compliance rate: 52.00%
  Violations avoided: 12
  Potential fines avoided: $120,000

Quality Statistics:
  Average quality score: 0.925

Business Metrics:
  Calculated revenue: $5,000.00
  Total cost savings: $120,000
```

## Future Enhancements

1. **Advanced Detection**: Integration with LLM fleet for context-aware detection
2. **Custom Frameworks**: Support for industry-specific compliance requirements
3. **Batch Optimization**: Parallel processing for large-scale deployments
4. **Quality Metrics**: ML-specific quality metrics (feature preservation, utility scoring)
5. **Audit Trail**: Comprehensive logging for compliance audits
6. **API Interface**: REST API for integration with ML pipelines

## References

- Pattern follows customs simulation in `src/economy/world_economy.py`
- Uses same architecture: AI agents, probabilistic processing, metrics calculation
- Results saved in JSON format for analysis and visualization