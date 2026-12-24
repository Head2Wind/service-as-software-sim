"""Tests for DataTrust simulation - Automated PII detection and anonymization"""

import pytest
import json
import tempfile
from pathlib import Path
from datetime import datetime

import sys
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from economy.data_trust import (
    DataTrustSimulation,
    PIIDetectionAgent,
    AnonymizationAgent,
    ComplianceValidationAgent,
    QualityAssuranceAgent,
    DataBatch,
    PIIEntity,
    PII_TYPES,
    ANONYMIZATION_METHODS,
    COMPLIANCE_FRAMEWORKS
)


class TestPIIAgents:
    """Test PII detection and anonymization agents"""
    
    def test_pii_detection_agent_initialization(self):
        """Test PII detection agent initializes correctly"""
        agent = PIIDetectionAgent()
        assert agent.agent_type == 'pii_detection'
        assert agent.accuracy_base == 0.92
        assert len(agent.detection_types) == len(PII_TYPES)
        assert agent.processed_items == 0
    
    def test_pii_detection(self):
        """Test PII detection finds entities"""
        agent = PIIDetectionAgent()
        test_data = "Sample patient data with John Smith SSN 123-45-6789"
        
        detected = agent.detect(test_data)
        
        # Should detect some PII entities (probabilistic)
        assert isinstance(detected, list)
        assert all(isinstance(e, PIIEntity) for e in detected)
    
    def test_pii_entity_structure(self):
        """Test PIIEntity has correct structure"""
        entity = PIIEntity('name', 0.95, (10, 20), "test context")
        
        assert entity.pii_type == 'name'
        assert entity.confidence == 0.95
        assert entity.location == (10, 20)
        assert entity.context == "test context"
        assert entity.anonymized is False
        assert entity.anonymization_method is None
    
    def test_anonymization_agent_initialization(self):
        """Test anonymization agent initializes correctly"""
        agent = AnonymizationAgent()
        assert agent.agent_type == 'anonymization'
        assert agent.accuracy_base == 0.95
        assert len(agent.methods) == len(ANONYMIZATION_METHODS)
    
    def test_anonymization_processing(self):
        """Test anonymization processes entities"""
        agent = AnonymizationAgent()
        entity = PIIEntity('ssn', 0.90, (5, 10), "SSN: 123-45-6789")
        
        success, method = agent.anonymize(entity)
        
        assert isinstance(success, bool)
        if success:
            assert entity.anonymized is True
            assert entity.anonymization_method in ANONYMIZATION_METHODS
    
    def test_compliance_validation_agent(self):
        """Test compliance validation agent"""
        agent = ComplianceValidationAgent()
        batch = DataBatch('test_batch', 1.0, 'healthcare')
        
        is_compliant, violations = agent.validate(batch)
        
        assert isinstance(is_compliant, bool)
        assert isinstance(violations, list)
        assert all(v in COMPLIANCE_FRAMEWORKS for v in violations)
    
    def test_quality_assurance_agent(self):
        """Test quality assurance agent"""
        agent = QualityAssuranceAgent()
        
        # Test with batch containing PII
        batch = DataBatch('test_batch', 2.0, 'fintech')
        batch.pii_entities = [
            PIIEntity('name', 0.92, (1, 2), "context"),
            PIIEntity('ssn', 0.88, (3, 4), "context")
        ]
        batch.pii_entities[0].anonymized = True
        batch.pii_entities[1].anonymized = True
        
        quality = agent.evaluate(batch)
        
        assert isinstance(quality, float)
        assert 0.0 <= quality <= 1.0


class TestDataBatch:
    """Test DataBatch functionality"""
    
    def test_data_batch_initialization(self):
        """Test DataBatch initializes with correct values"""
        batch = DataBatch('batch_001', 3.5, 'ecommerce')
        
        assert batch.batch_id == 'batch_001'
        assert batch.size_gb == 3.5
        assert batch.source == 'ecommerce'
        assert batch.pii_entities == []
        assert batch.processed is False
        assert batch.compliance_validated is False
        assert batch.quality_score == 0.0
        assert batch.processing_time == 0.0
    
    def test_data_batch_with_pii(self):
        """Test DataBatch with PII entities"""
        batch = DataBatch('batch_002', 1.0, 'healthcare')
        
        entities = [
            PIIEntity('name', 0.95, (0, 0), "patient name"),
            PIIEntity('dob', 0.87, (10, 5), "date of birth"),
        ]
        batch.pii_entities = entities
        
        assert len(batch.pii_entities) == 2
        assert batch.pii_entities[0].pii_type == 'name'


class TestDataTrustSimulation:
    """Test main DataTrust simulation"""
    
    def test_simulation_initialization(self):
        """Test simulation initializes all agents"""
        sim = DataTrustSimulation()
        
        assert sim.detection_agent is not None
        assert sim.anonymization_agent is not None
        assert sim.compliance_agent is not None
        assert sim.qa_agent is not None
        
        assert sim.revenue_per_gb == 0.10
        assert sim.monthly_unlimited == 5000
        assert len(sim.batches) == 0
    
    def test_create_batch(self):
        """Test batch creation"""
        sim = DataTrustSimulation()
        batch = sim.create_batch('test_batch', 2.5, 'fintech')
        
        assert batch.batch_id == 'test_batch'
        assert batch.size_gb == 2.5
        assert batch.source == 'fintech'
        assert len(sim.batches) == 1
    
    def test_process_batch(self):
        """Test batch processing through all agents"""
        sim = DataTrustSimulation()
        batch = sim.create_batch('process_test', 1.0, 'healthcare')
        
        result = sim.process_batch(batch)
        
        assert 'batch_id' in result
        assert 'pii_detected' in result
        assert 'pii_anonymized' in result
        assert 'compliance_valid' in result
        assert 'quality_score' in result
        assert 'processing_time' in result
        
        assert batch.processed is True
        assert batch.processing_time > 0
    
    def test_run_simulation_small(self):
        """Test running simulation with small number of batches"""
        sim = DataTrustSimulation()
        results = sim.run_simulation(num_batches=5)
        
        assert 'timestamp' in results
        assert 'total_batches' in results
        assert results['total_batches'] == 5
        assert 'pii_statistics' in results
        assert 'compliance_statistics' in results
        assert 'quality_statistics' in results
        assert 'business_metrics' in results
    
    def test_simulation_metrics(self):
        """Test simulation calculates metrics correctly"""
        sim = DataTrustSimulation()
        results = sim.run_simulation(num_batches=10)
        
        # Check metric ranges
        assert results['total_data_processed_gb'] > 0
        assert results['processing_speed_gbps'] > 0
        assert 0.0 <= results['pii_statistics']['anonymization_rate'] <= 1.0
        assert 0.0 <= results['compliance_statistics']['compliance_rate'] <= 1.0
        assert 0.0 <= results['quality_statistics']['average_quality_score'] <= 1.0
    
    def test_business_metrics_calculation(self):
        """Test business metrics are calculated"""
        sim = DataTrustSimulation()
        results = sim.run_simulation(num_batches=8)
        
        biz = results['business_metrics']
        assert biz['revenue_per_gb'] == 0.10
        assert biz['monthly_unlimited_cost'] == 5000
        assert biz['calculated_revenue'] > 0
        assert biz['total_cost_savings'] >= 0
    
    def test_agent_performance_tracking(self):
        """Test agent performance is tracked"""
        sim = DataTrustSimulation()
        results = sim.run_simulation(num_batches=5)
        
        perf = results['agent_performance']
        
        assert 'detection_agent' in perf
        assert 'anonymization_agent' in perf
        assert 'compliance_agent' in perf
        assert 'qa_agent' in perf
        
        for agent_name, agent_data in perf.items():
            assert agent_data['processed_items'] >= 0
            assert 0.0 <= agent_data['avg_accuracy'] <= 1.0
    
    def test_save_results(self):
        """Test saving results to JSON file"""
        sim = DataTrustSimulation()
        results = sim.run_simulation(num_batches=3)
        
        with tempfile.TemporaryDirectory() as tmpdir:
            output_path = Path(tmpdir) / "test_results.json"
            saved_path = sim.save_results(results, str(output_path))
            
            assert saved_path.exists()
            
            # Verify JSON is valid
            with open(saved_path, 'r') as f:
                loaded = json.load(f)
            
            assert loaded['total_batches'] == 3
            assert 'timestamp' in loaded


class TestSimulationOutput:
    """Test simulation output structure and content"""
    
    def test_output_structure(self):
        """Test output has all required sections"""
        sim = DataTrustSimulation()
        results = sim.run_simulation(num_batches=5)
        
        required_sections = [
            'timestamp',
            'simulation_duration_sec',
            'total_batches',
            'total_data_processed_gb',
            'processing_speed_gbps',
            'pii_statistics',
            'compliance_statistics',
            'quality_statistics',
            'agent_performance',
            'business_metrics',
            'batch_results'
        ]
        
        for section in required_sections:
            assert section in results, f"Missing section: {section}"
    
    def test_pii_statistics_structure(self):
        """Test PII statistics has correct structure"""
        sim = DataTrustSimulation()
        results = sim.run_simulation(num_batches=5)
        
        pii_stats = results['pii_statistics']
        assert 'total_detected' in pii_stats
        assert 'total_anonymized' in pii_stats
        assert 'anonymization_rate' in pii_stats
        
        assert pii_stats['total_detected'] >= 0
        assert pii_stats['total_anonymized'] >= 0
        assert 0.0 <= pii_stats['anonymization_rate'] <= 1.0
    
    def test_compliance_statistics_structure(self):
        """Test compliance statistics has correct structure"""
        sim = DataTrustSimulation()
        results = sim.run_simulation(num_batches=5)
        
        comp_stats = results['compliance_statistics']
        assert 'compliance_rate' in comp_stats
        assert 'violations_avoided' in comp_stats
        assert 'potential_fines_avoided' in comp_stats
        
        assert 0.0 <= comp_stats['compliance_rate'] <= 1.0
        assert comp_stats['violations_avoided'] >= 0
        assert comp_stats['potential_fines_avoided'] >= 0
    
    def test_batch_results_structure(self):
        """Test batch results array is populated"""
        sim = DataTrustSimulation()
        results = sim.run_simulation(num_batches=5)
        
        batch_results = results['batch_results']
        assert isinstance(batch_results, list)
        assert len(batch_results) == 5
        
        for batch_result in batch_results:
            assert 'batch_id' in batch_result
            assert 'pii_detected' in batch_result
            assert 'pii_anonymized' in batch_result
            assert 'compliance_valid' in batch_result
            assert 'quality_score' in batch_result


if __name__ == "__main__":
    pytest.main([__file__, "-v"])