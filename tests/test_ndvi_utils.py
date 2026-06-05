"""
test_ndvi_utils.py
------------------
Tests for ndvi_utils.py functions.
"""

import numpy as np
import sys
sys.path.append('..')

from src.ndvi_utils import interpret_pixel, get_band_stats

def test_water_body():
    """Negative NDVI and high NDMI should be water."""
    result = interpret_pixel(ndvi = -0.2, nbr = 0.0, ndmi = 0.5)
    assert result == "Water body"

def test_burned_area():
    """Negative NBR should indicate burned area."""
    result = interpret_pixel(ndvi=0.3, nbr=-0.2, ndmi=0.1)
    assert result == "Burned or disturbed area"


def test_dense_healthy():
    """High NDVI and high NDMI should be dense healthy vegetation."""
    result = interpret_pixel(ndvi=0.7, nbr=0.3, ndmi=0.5)
    assert result == "Dense healthy vegetation (high moisture)"


def test_no_data():
    """NaN values should return no data message."""
    result = interpret_pixel(ndvi=np.nan, nbr=0.1, ndmi=0.1)
    assert result == "No data (cloud or missing)"


def test_moderate_dry():
    """Moderate NDVI with low moisture should be dry/stressed."""
    result = interpret_pixel(ndvi=0.3, nbr=0.0, ndmi=0.1)
    assert result == "Moderate vegetation (dry/stressed)"


# get_band_stats tests 

def test_band_stats_shape():
    """Should return one stats dict per band."""
    fake_data = np.random.rand(3, 10, 10).astype(np.float32)
    stats = get_band_stats(fake_data)
    assert len(stats) == 3


def test_band_stats_names():
    """Should have correct band names."""
    fake_data = np.random.rand(3, 10, 10).astype(np.float32)
    stats = get_band_stats(fake_data)
    assert stats[0]['name'] == 'NDVI'
    assert stats[1]['name'] == 'NBR'
    assert stats[2]['name'] == 'NDMI'


def test_band_stats_nan_handling():
    """NaN pixels should be counted correctly."""
    fake_data = np.random.rand(3, 10, 10).astype(np.float32)
    fake_data[0, 0, 0] = np.nan   # introduce one NaN
    fake_data[0, 0, 1] = np.nan   # introduce another NaN
    stats = get_band_stats(fake_data)
    assert stats[0]['nan_pixels'] == 2
    assert stats[0]['valid_pixels'] == 98    
