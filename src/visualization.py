"""
visualization.py
----------------
Functions for visualizing Sentinel-2 
vegetation index data.

Author: Harisankar Harikumar
"""

import numpy as np
import matplotlib.pyplot as plt


def plot_indices(data, title="Sentinel-2 Vegetation Indices"):
    """
    Plot all three vegetation index bands side by side.

    Parameters:
        data:  numpy array of shape (bands, height, width)
        title: string, plot title
    """
    fig, axes = plt.subplots(1, 3, figsize=(18, 6))

    bands_info = [
        ('NDVI', 'RdYlGn', -1, 1),
        ('NBR',  'RdYlGn', -1, 1),
        ('NDMI', 'RdYlBu', -1, 1),
    ]

    for i, (name, cmap, vmin, vmax) in enumerate(bands_info):
        img = axes[i].imshow(data[i],
                             cmap=cmap,
                             vmin=vmin,
                             vmax=vmax)
        axes[i].set_title(f'{name}\nMean: {np.nanmean(data[i]):.3f}',
                          fontsize=12)
        plt.colorbar(img, ax=axes[i], shrink=0.8)
        axes[i].axis('off')

    plt.suptitle(title, fontsize=14)
    plt.tight_layout()
    plt.show()


def plot_distributions(data):
    """
    Plot histogram distributions for all three bands.

    Parameters:
        data: numpy array of shape (bands, height, width)
    """
    fig, axes = plt.subplots(1, 3, figsize=(15, 4))

    bands_info = [
        ('NDVI', 'green'),
        ('NBR',  'orange'),
        ('NDMI', 'blue'),
    ]

    for i, (name, color) in enumerate(bands_info):
        valid_pixels = data[i].flatten()
        valid_pixels = valid_pixels[~np.isnan(valid_pixels)]

        axes[i].hist(valid_pixels, bins=100,
                     color=color,
                     alpha=0.7,
                     edgecolor='none')
        axes[i].axvline(np.mean(valid_pixels),
                        color='black',
                        linestyle='--',
                        label=f'Mean: {np.mean(valid_pixels):.3f}')
        axes[i].set_title(f'{name} Distribution')
        axes[i].set_xlabel('Index Value')
        axes[i].set_ylabel('Pixel Count')
        axes[i].legend()

    plt.suptitle('Distribution of Vegetation Indices', fontsize=14)
    plt.tight_layout()
    plt.show()