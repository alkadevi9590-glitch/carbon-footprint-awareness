import pytest
from app import CarbonEngine

def test_transport_calculation_logic():
    # Petrol vehicle logic test
    assert CarbonEngine.calculate_transport(10, "Petrol/Diesel Car") == 4.04
    # Zero emission walking test
    assert CarbonEngine.calculate_transport(50, "Walking/Cycling") == 0.00

def test_energy_with_clean_incentive():
    # Test 10 kWh energy usage with 50% solar offset
    # Base: 10 * 0.380 = 3.8. 50% reduction = 1.9
    assert CarbonEngine.calculate_energy(10, 50) == 1.90