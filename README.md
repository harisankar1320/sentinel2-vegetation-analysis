# Sentinel-2 Vegetation Index Visualiser

A professional remote sensing pipeline for loading, analysing, 
and visualising vegetation indices from Sentinel-2 satellite imagery.

Built with Python, Rasterio, NumPy, and Matplotlib.

---

## Project Structure

NDVI Visualiser/
├── notebooks/         # Exploration and analysis
├── src/               # Core Python modules
│   ├── ndvi_utils.py      # Data loading and analysis
│   └── visualization.py   # Plotting functions
├── tests/             # Unit tests (pytest)
├── data/              # Satellite data (not tracked by git)
├── Dockerfile         # Container setup
└── requirements.txt   # Python dependencies

---

## Vegetation Indices

### NDVI — Normalized Difference Vegetation Index

$$NDVI = \frac{NIR - Red}{NIR + Red}$$

Measures vegetation health. Range: -1 to +1.  
Values above 0.5 indicate dense healthy vegetation.

### NBR — Normalized Burn Ratio

$$NBR = \frac{NIR - SWIR}{NIR + SWIR}$$

Detects burned areas and fire damage. Negative values 
indicate recently burned or disturbed land.

### NDMI — Normalized Difference Moisture Index

$$NDMI = \frac{NIR - SWIR1}{NIR + SWIR1}$$

Measures vegetation water content and moisture stress.

---

## Key Findings

Analysis of a Sentinel-2 scene over South America 
(EPSG:32720, 10m resolution, ~110×110 km):

- All three indices show a **bimodal distribution**
- Two distinct land cover populations identified:
  - Degraded/disturbed land (lower index values)
  - Dense healthy forest (higher index values)
- ~7% of pixels masked as cloud/no-data
- Centre of scene shows evidence of burn disturbance (NBR < -0.1)

---

## Setup and Usage

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/ndvi-visualiser.git
cd ndvi-visualiser
```

### 2. Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run tests
```bash
pytest tests/ -v
```

### 5. Open notebook
```bash
jupyter notebook notebooks/explore.ipynb
```

---

## Docker

```bash
docker build -t ndvi-visualiser .
docker run ndvi-visualiser
```

---

## Author

**Harisankar Harikumar**  
MSc Remote Sensing and Geoinformatics  
Karlsruhe Institute of Technology