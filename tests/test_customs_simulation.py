"""
Test Customs-as-a-Service Simulation

Tests:
- Regulatory data feeds (Federal Register, USITC HTS)
- Chance-o-Meter predictions
- Duty rate lookups
"""

import asyncio
import sys
from pathlib import Path
import pytest

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.feeds.regulatory_feeds import RegulatoryFeedService
from src.prediction.chance_o_meter import ChanceOMeter
from src.fleet.router import FleetRouter


@pytest.mark.asyncio
async def test_regulatory_feeds():
    """Test regulatory data feed integration."""
    
    print("=" * 80)
    print("TEST 1: REGULATORY DATA FEEDS")
    print("=" * 80)
    
    feeds = RegulatoryFeedService()
    
    # Test 1a: Monitor for tariff changes
    print("\n[1a] Monitoring Federal Register for tariff changes (last 7 days)...")
    changes = await feeds.monitor_changes(days_back=7)
    print(f"  Found {len(changes)} tariff-related documents")
    
    if changes:
        print("\n  Recent changes:")
        for change in changes[:5]:  # Show first 5
            print(f"    - {change.description[:60]}...")
            print(f"      Type: {change.change_type.value}")
            print(f"      HTS codes: {', '.join(change.hts_codes[:3])}")
            print(f"      Effective: {change.effective_date.strftime('%Y-%m-%d')}")
    
    # Test 1b: Look up duty rate
    print("\n[1b] Looking up duty rate for HTS 8471.30.0100 (laptop computers)...")
    duty_info = await feeds.lookup_duty_rate("8471.30.0100", "CN")
    print(f"  Base rate: {duty_info.base_rate:.1%}")
    print(f"  Additional tariffs: {len(duty_info.additional_tariffs)}")
    for tariff_type, rate in duty_info.additional_tariffs:
        print(f"    - {tariff_type}: {rate:.1%}")
    print(f"  Total rate: {duty_info.total_rate:.1%}")
    print(f"  FTA eligible: {duty_info.fta_eligible}")
    
    # Test 1c: Extract HTS codes from text
    print("\n[1c] Testing HTS code extraction...")
    test_text = "The HTS code 8471.30.0100 covers portable computers. Additional tariffs apply to 8471.30.0190."
    extracted = feeds._extract_hts_codes(test_text)
    print(f"  Extracted {len(extracted)} HTS codes: {extracted}")
    
    await feeds.close()
    print("\n✓ Regulatory feeds test complete")


@pytest.mark.asyncio
async def test_chance_o_meter():
    """Test Chance-o-Meter predictions."""
    
    print("\n" + "=" * 80)
    print("TEST 2: CHANCE-O-METER PREDICTIONS")
    print("=" * 80)
    
    # Initialize LLM fleet
    print("\n[2a] Initializing LLM fleet...")
    fleet = FleetRouter(base_url="http://10.11.12.175:4010")
    
    # Initialize chance-o-meter
    print("[2b] Initializing Chance-o-Meter...")
    predictor = ChanceOMeter(llm_router=fleet)
    
    # Test prediction
    print("\n[2c] Predicting tariff change probability...")
    print("  HTS Code: 8471.30.0100 (laptop computers)")
    print("  Country: CN (China)")
    print("  Horizon: 60 days")
    
    prediction = await predictor.predict_change_probability(
        hts_code="8471.30.0100",
        country_of_origin="CN",
        time_horizon_days=60
    )
    
    print(f"\n  Results:")
    print(f"    Probability: {prediction.probability:.1%}")
    print(f"    Confidence: {prediction.confidence:.1%}")
    print(f"    Expected change:")
    print(f"      Min increase: {prediction.expected_change['min_increase']:.1%}")
    print(f"      Max increase: {prediction.expected_change['max_increase']:.1%}")
    print(f"      Likely increase: {prediction.expected_change['likely_increase']:.1%}")
    
    print(f"\n  Signals ({len(prediction.signals)}):")
    for signal in prediction.signals:
        print(f"    - [{signal['strength'].upper()}] {signal['type']}: {signal['detail']}")
    
    print("\n✓ Chance-o-Meter test complete")


@pytest.mark.asyncio
async def test_integration():
    """Test integration of feeds + chance-o-meter."""
    
    print("\n" + "=" * 80)
    print("TEST 3: INTEGRATION TEST")
    print("=" * 80)
    
    # Initialize components
    feeds = RegulatoryFeedService()
    fleet = FleetRouter(base_url="http://10.11.12.175:4010")
    predictor = ChanceOMeter(llm_router=fleet, regulatory_feeds=feeds)
    
    # Simulate customer portfolio check
    print("\n[3a] Simulating customer portfolio check...")
    print("  Customer imports: Laptops from China")
    print("  HTS codes: 8471.30.0100, 8471.30.0190")
    
    customer_hts_codes = ["8471.30.0100", "8471.30.0190"]
    
    for hts_code in customer_hts_codes:
        print(f"\n  Checking {hts_code}...")
        
        # Get duty rate
        duty_info = await feeds.lookup_duty_rate(hts_code, "CN")
        print(f"    Current duty rate: {duty_info.total_rate:.1%}")
        
        # Predict change probability
        prediction = await predictor.predict_change_probability(
            hts_code=hts_code,
            country_of_origin="CN",
            time_horizon_days=60
        )
        
        print(f"    Change probability (60 days): {prediction.probability:.1%}")
        
        if prediction.probability > 0.50:
            print(f"    ⚠️  WARNING: High probability of tariff change!")
            print(f"       Expected increase: {prediction.expected_change['likely_increase']:.1%}")
        else:
            print(f"    ✓ Low risk of tariff change")
    
    await feeds.close()
    print("\n✓ Integration test complete")


async def main():
    """Run all tests."""
    
    print("\n" + "=" * 80)
    print("CUSTOMS-AS-A-SERVICE SIMULATION - INTEGRATION TESTS")
    print("=" * 80)
    
    try:
        await test_regulatory_feeds()
        await test_chance_o_meter()
        await test_integration()
        
        print("\n" + "=" * 80)
        print("ALL TESTS PASSED ✓")
        print("=" * 80)
        
    except Exception as e:
        print(f"\n✗ TEST FAILED: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())