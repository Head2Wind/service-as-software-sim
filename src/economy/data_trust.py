# DataTrust Simulation - Automated PII Detection and Anonymization
# Models: PII detection accuracy, data utilization score, processing speed, compliance violations avoided
# AI Agents: PII detection, anonymization, compliance validation, quality assurance

import time
import json
import random
import statistics
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Tuple, Optional

# Constants
PII_TYPES = ['name', 'ssn', 'email', 'phone', 'address', 'dob', 'credit_card', 'medical_record']
ANONYMIZATION_METHODS = ['masking', 'pseudonymization', 'generalization', 'synthetic_generation', 'hashing']
COMPLIANCE_FRAMEWORKS = ['GDPR', 'CCPA', 'HIPAA', 'PCI_DSS']

class PIIEntity:
    """Represents a detected PII entity"""
    def __init__(self, pii_type: str, confidence: float, location: Tuple[int, int], context: str):
        self.pii_type = pii_type
        self.confidence = confidence
        self.location = location
        self.context = context
        self.anonymized = False
        self.anonymization_method: Optional[str] = None

class DataBatch:
    """Represents a batch of training data"""
    def __init__(self, batch_id: str, size_gb: float, source: str):
        self.batch_id = batch_id
        self.size_gb = size_gb
        self.source = source
        self.pii_entities: List[PIIEntity] = []
        self.processed = False
        self.compliance_validated = False
        self.quality_score = 0.0
        self.processing_time = 0.0

class AIAgent:
    """Base AI Agent class"""
    def __init__(self, agent_type: str, accuracy_base: float):
        self.agent_type = agent_type
        self.accuracy_base = accuracy_base
        self.processed_items = 0
        self.accuracy_history = []

    def process(self, item) -> Tuple[bool, float]:
        """Process item with accuracy based on base accuracy + random variation"""
        accuracy = self.accuracy_base + random.gauss(0, 0.05)
        accuracy = max(0.0, min(1.0, accuracy))
        success = random.random() < accuracy
        self.processed_items += 1
        self.accuracy_history.append(accuracy)
        return success, accuracy

class PIIDetectionAgent(AIAgent):
    """Specialized agent for PII detection"""
    def __init__(self):
        super().__init__('pii_detection', 0.92)
        self.detection_types = PII_TYPES

    def detect(self, data_text: str) -> List[PIIEntity]:
        """Detect PII entities in data"""
        detected = []
        # Simulate detection based on PII types and context
        for pii_type in self.detection_types:
            if random.random() < self.accuracy_base:  # Detection probability
                confidence = self.accuracy_base + random.gauss(0, 0.08)
                confidence = max(0.5, min(1.0, confidence))
                location = (random.randint(0, len(data_text)), random.randint(0, 100))
                entity = PIIEntity(pii_type, confidence, location, data_text[:50])
                detected.append(entity)
        return detected

class AnonymizationAgent(AIAgent):
    """Specialized agent for data anonymization"""
    def __init__(self):
        super().__init__('anonymization', 0.95)
        self.methods = ANONYMIZATION_METHODS

    def anonymize(self, entity: PIIEntity) -> Tuple[bool, Optional[str]]:
        """Anonymize PII entity using best method"""
        # Select method based on entity type and context
        method = random.choice(self.methods)
        success, accuracy = self.process(entity)
        if success:
            entity.anonymized = True
            entity.anonymization_method = method
            return True, method
        return False, None

class ComplianceValidationAgent(AIAgent):
    """Specialized agent for compliance validation"""
    def __init__(self):
        super().__init__('compliance_validation', 0.89)
        self.frameworks = COMPLIANCE_FRAMEWORKS

    def validate(self, batch: DataBatch) -> Tuple[bool, List[str]]:
        """Validate batch against compliance frameworks"""
        violations = []
        for framework in self.frameworks:
            success, accuracy = self.process(batch)
            if not success:
                violations.append(framework)
        self.processed_items += 1
        return len(violations) == 0, violations

class QualityAssuranceAgent(AIAgent):
    """Specialized agent for quality assurance"""
    def __init__(self):
        super().__init__('quality_assurance', 0.91)

    def evaluate(self, batch: DataBatch) -> float:
        """Evaluate data quality after anonymization"""
        if not batch.pii_entities:
            return 0.5  # No PII found, baseline quality

        # Quality based on anonymization success and coverage
        anonymized_count = sum(1 for e in batch.pii_entities if e.anonymized)
        coverage = anonymized_count / len(batch.pii_entities)
        accuracy_score = statistics.mean([e.confidence for e in batch.pii_entities])

        quality = (coverage * 0.6 + accuracy_score * 0.4)
        success, accuracy = self.process(batch)
        self.processed_items += 1
        return quality

class DataTrustSimulation:
    """Main simulation orchestrator"""
    def __init__(self):
        self.detection_agent = PIIDetectionAgent()
        self.anonymization_agent = AnonymizationAgent()
        self.compliance_agent = ComplianceValidationAgent()
        self.qa_agent = QualityAssuranceAgent()

        self.batches: List[DataBatch] = []
        self.total_pii_detected = 0
        self.total_pii_anonymized = 0
        self.compliance_violations_avoided = 0
        self.processing_start_time = None
        self.processing_end_time = None

        # Business metrics
        self.revenue_per_gb = 0.10  # $0.10/GB
        self.monthly_unlimited = 5000  # $5K/month unlimited
        self.total_data_processed_gb = 0.0

    def create_batch(self, batch_id: str, size_gb: float, source: str) -> DataBatch:
        """Create a new data batch"""
        batch = DataBatch(batch_id, size_gb, source)
        self.batches.append(batch)
        return batch

    def process_batch(self, batch: DataBatch) -> Dict:
        """Process a single data batch through all agents"""
        start_time = time.time()

        # Step 1: PII Detection
        data_text = f"Sample data from {batch.source} batch {batch.batch_id}"
        pii_entities = self.detection_agent.detect(data_text)
        batch.pii_entities = pii_entities
        self.total_pii_detected += len(pii_entities)

        # Step 2: Anonymization
        for entity in pii_entities:
            success, method = self.anonymization_agent.anonymize(entity)
            if success:
                self.total_pii_anonymized += 1

        # Step 3: Compliance Validation
        is_compliant, violations = self.compliance_agent.validate(batch)
        batch.compliance_validated = is_compliant
        if not is_compliant:
            # Simulate fixing violations (additional processing)
            self.compliance_violations_avoided += 1

        # Step 4: Quality Assurance
        quality_score = self.qa_agent.evaluate(batch)
        batch.quality_score = quality_score

        batch.processed = True
        batch.processing_time = time.time() - start_time
        self.total_data_processed_gb += batch.size_gb

        return {
            'batch_id': batch.batch_id,
            'pii_detected': len(pii_entities),
            'pii_anonymized': sum(1 for e in pii_entities if e.anonymized),
            'compliance_valid': is_compliant,
            'violations': violations,
            'quality_score': quality_score,
            'processing_time': batch.processing_time,
            'size_gb': batch.size_gb
        }

    def run_simulation(self, num_batches: int = 20) -> Dict:
        """Run complete simulation"""
        self.processing_start_time = time.time()

        # Create batches
        sources = ['healthcare', 'fintech', 'ecommerce']
        for i in range(num_batches):
            size_gb = random.uniform(0.5, 5.0)
            source = random.choice(sources)
            batch = self.create_batch(f"batch_{i+1}", size_gb, source)

        # Process all batches
        results = []
        for batch in self.batches:
            result = self.process_batch(batch)
            results.append(result)

        self.processing_end_time = time.time()

        # Calculate metrics
        total_time = self.processing_end_time - self.processing_start_time
        avg_quality = statistics.mean([b.quality_score for b in self.batches])
        compliance_rate = sum(1 for b in self.batches if b.compliance_validated) / len(self.batches)
        anonymization_rate = self.total_pii_anonymized / max(self.total_pii_detected, 1)
        processing_speed = self.total_data_processed_gb / max(total_time, 0.001)  # GB/sec

        # Revenue calculation
        revenue_per_gb = self.total_data_processed_gb * self.revenue_per_gb
        monthly_cost = self.monthly_unlimited
        revenue = max(revenue_per_gb, monthly_cost)

        # Business metrics
        compliance_violations_avoided = self.compliance_violations_avoided
        potential_fines = compliance_violations_avoided * 10000  # $10K per violation avoided

        # Helper for safe mean calculation
        def safe_mean(history):
            return statistics.mean(history) if history else 0.0

        simulation_results = {
            'timestamp': datetime.now().isoformat(),
            'simulation_duration_sec': total_time,
            'total_batches': num_batches,
            'total_data_processed_gb': self.total_data_processed_gb,
            'processing_speed_gbps': processing_speed,
            'pii_statistics': {
                'total_detected': self.total_pii_detected,
                'total_anonymized': self.total_pii_anonymized,
                'anonymization_rate': anonymization_rate
            },
            'compliance_statistics': {
                'compliance_rate': compliance_rate,
                'violations_avoided': compliance_violations_avoided,
                'potential_fines_avoided': potential_fines
            },
            'quality_statistics': {
                'average_quality_score': avg_quality,
                'quality_distribution': [b.quality_score for b in self.batches]
            },
            'agent_performance': {
                'detection_agent': {
                    'processed_items': self.detection_agent.processed_items,
                    'avg_accuracy': safe_mean(self.detection_agent.accuracy_history)
                },
                'anonymization_agent': {
                    'processed_items': self.anonymization_agent.processed_items,
                    'avg_accuracy': safe_mean(self.anonymization_agent.accuracy_history)
                },
                'compliance_agent': {
                    'processed_items': self.compliance_agent.processed_items,
                    'avg_accuracy': safe_mean(self.compliance_agent.accuracy_history)
                },
                'qa_agent': {
                    'processed_items': self.qa_agent.processed_items,
                    'avg_accuracy': safe_mean(self.qa_agent.accuracy_history)
                }
            },
            'business_metrics': {
                'revenue_per_gb': self.revenue_per_gb,
                'monthly_unlimited_cost': self.monthly_unlimited,
                'calculated_revenue': revenue,
                'total_cost_savings': potential_fines
            },
            'batch_results': results
        }

        return simulation_results

    def save_results(self, results: Dict, output_path: str):
        """Save simulation results to JSON file"""
        output_file = Path(output_path)
        output_file.parent.mkdir(parents=True, exist_ok=True)

        with open(output_file, 'w') as f:
            json.dump(results, f, indent=2, default=str)

        return output_file

def main():
    """Main execution function"""
    print("DataTrust Simulation - Automated PII Detection and Anonymization")
    print("=" * 70)

    # Run simulation
    sim = DataTrustSimulation()
    results = sim.run_simulation(num_batches=25)

    # Save results
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_path = f"simulations/data_trust_{timestamp}.json"
    saved_path = sim.save_results(results, output_path)

    # Display summary
    print(f"\nSimulation completed in {results['simulation_duration_sec']:.2f} seconds")
    print(f"Processed {results['total_data_processed_gb']:.2f} GB across {results['total_batches']} batches")
    print(f"Processing speed: {results['processing_speed_gbps']:.2f} GB/sec")
    print(f"\nPII Statistics:")
    print(f"  Detected: {results['pii_statistics']['total_detected']}")
    print(f"  Anonymized: {results['pii_statistics']['total_anonymized']}")
    print(f"  Anonymization rate: {results['pii_statistics']['anonymization_rate']:.2%}")
    print(f"\nCompliance Statistics:")
    print(f"  Compliance rate: {results['compliance_statistics']['compliance_rate']:.2%}")
    print(f"  Violations avoided: {results['compliance_statistics']['violations_avoided']}")
    print(f"  Potential fines avoided: ${results['compliance_statistics']['potential_fines_avoided']:,}")
    print(f"\nQuality Statistics:")
    print(f"  Average quality score: {results['quality_statistics']['average_quality_score']:.3f}")
    print(f"\nBusiness Metrics:")
    print(f"  Calculated revenue: ${results['business_metrics']['calculated_revenue']:.2f}")
    print(f"  Total cost savings: ${results['business_metrics']['total_cost_savings']:,}")
    print(f"\nResults saved to: {saved_path}")

    return results

if __name__ == "__main__":
    main()