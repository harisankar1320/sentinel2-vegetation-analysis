"""
ndvi_utils.py
-------------
Utility functions for loading and analysing
Sentinel-2 vegetation index data.

Author: Harisankar Harikumar
"""

import numpy as np
import rasterio


def load_data(filepath):
    """
    Load a multi-band GeoTIFF file.

    Parameters:
        filepath: str, path to the .tif file

    Returns:
        data: numpy array of shape (bands, height, width)
        meta: dictionary of file metadata
    """
    with rasterio.open(filepath) as src:
        data = src.read()
        meta = {
            "crs":    src.crs,
            "width":  src.width,
            "height": src.height,
            "count":  src.count,
            "dtype":  src.dtypes,
        }
    return data, meta


def get_band_stats(data):
    """
    Calculate statistics for each band, ignoring NaN values.

    Parameters:
        data: numpy array of shape (bands, height, width)

    Returns:
        stats: list of dictionaries, one per band
    """
    band_names = ['NDVI', 'NBR', 'NDMI']
    stats = []

    for i, name in enumerate(band_names):
        band = data[i]
        stats.append({
            "name":          name,
            "min":           np.nanmin(band),
            "max":           np.nanmax(band),
            "mean":          np.nanmean(band),
            "total_pixels":  band.size,
            "nan_pixels":    np.isnan(band).sum(),
            "valid_pixels":  (~np.isnan(band)).sum(),
        })

    return stats


def interpret_pixel(ndvi, nbr, ndmi):
    """
    Interpret land surface condition using three indices.

    Parameters:
        ndvi: float, vegetation health (-1 to 1)
        nbr:  float, burn ratio (-1 to 1)
        ndmi: float, moisture index (-1 to 1)

    Returns:
        interpretation: string describing land cover condition
    """
    if np.isnan(ndvi) or np.isnan(nbr) or np.isnan(ndmi):
        return "No data (cloud or missing)"

    if ndvi < 0 and ndmi > 0.3:
        return "Water body"

    if nbr < -0.1:
        return "Burned or disturbed area"

    if ndvi > 0.5 and ndmi > 0.2:
        return "Dense healthy vegetation (high moisture)"
    elif ndvi > 0.5 and ndmi <= 0.2:
        return "Dense vegetation (moisture stressed)"
    elif ndvi > 0.2 and ndmi > 0.2:
        return "Moderate vegetation (adequate moisture)"
    elif ndvi > 0.2 and ndmi <= 0.2:
        return "Moderate vegetation (dry/stressed)"
    elif ndvi > 0:
        return "Sparse vegetation or bare soil"
    else:
        return "Non-vegetated surface"