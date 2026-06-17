# Example test file (e.g., tests/test_calculations.py)
import pytest
from src.calculations import area_of_circle, get_nth_fibonacci


class TestAreaOfCircle:
    def test_positive_radius(self):
        assert area_of_circle(1) == pytest.approx(3.14159, rel=1e-4)
        assert area_of_circle(5) == pytest.approx(78.539, rel=1e-3)
    
    def test_zero_radius(self):
        assert area_of_circle(0) == 0
    
    def test_negative_radius(self):
        with pytest.raises(ValueError, match="Radius cannot be negative"):
            area_of_circle(-1)


class TestFibonacci:
    def test_base_cases(self):
        assert get_nth_fibonacci(0) == 0
        assert get_nth_fibonacci(1) == 1
    
    def test_positive_n(self):
        assert get_nth_fibonacci(2) == 1
        assert get_nth_fibonacci(3) == 2
        assert get_nth_fibonacci(5) == 5
        assert get_nth_fibonacci(10) == 55
    
    def test_negative_n(self):
        with pytest.raises(ValueError, match="n cannot be negative"):
            get_nth_fibonacci(-1)