# Baker Lake Data Processing Pipeline — Fleet Distribution Plan

**Property:** 45028 Baker Lake Rd, Concrete, WA 98237  
**Date:** 2026-07-05  
**Status:** Phase 1 — Desktop Analysis Setup

---

## 📊 Storage Analysis

### Current Status
- **Scratch Directory:** `C:\Users\Ken\AppData\Local\hermes\cache\scratch` (0 bytes used)
- **Repo Directory:** `B:\repos\service-as-software-sim` (2.0 MB used)
- **Available Disk Space:** 28 GB (89% used)

### Data Requirements Estimate
| Data Type | Estimated Size | Format | Priority |
|-----------|----------------|--------|----------|
| **LiDAR** | 500MB - 2GB | LAZ (compressed) + derived products | HIGH |
| **Satellite (Sentinel-2)** | 100MB - 500MB | Multi-band TIFF | HIGH |
| **Parcel Data** | 10MB - 50MB | Shapefile/GeoJSON | MEDIUM |
| **Flood Maps (FEMA)** | 50MB - 200MB | Shapefile/GeoTIFF | MEDIUM |
| **Wetlands (USFWS)** | 50MB - 200MB | Shapefile | MEDIUM |
| **Geology (WA GS)** | 100MB - 500MB | Shapefile/GeoTIFF | MEDIUM |
| **Derived Products** | 100MB - 500MB | GeoTIFF/Shapefile | HIGH |

**Total Estimated:** 0.9GB - 3.9GB

### Storage Strategy
1. **Raw Data:** Store in scratch directory (`C:\Users\Ken\AppData\Local\hermes\cache\scratch\baker-lake-data\`)
2. **Processed Data:** Store in repo (`B:\repos\service-as-software-sim\baker-lake-purchase\data\`)
3. **Compression:** Use LAZ for LiDAR, compressed GeoTIFF for imagery
4. **Cleanup:** Delete raw data after processing to save space

---

## 🚀 Fleet Distribution Plan

### Node Capabilities

| Node | Model | Context | GPU | Best For |
|------|-------|---------|-----|----------|
| **gpu-d2jdrn3** (.240) | qwen3.8-27b-64k | 64k tokens | High-end | Complex analysis, synthesis, report generation |
| **gpu-clmqw54** (.221) | qwen2.5:7b | 4k-8k tokens | Mid-range | Preprocessing, simple extraction, batch tasks |
| **gpu-clmqw54** (.221) | gemma3:4b | 4k-8k tokens | Mid-range | Data validation, classification, metadata |
| **gpu-clmqw54** (.221) | nomic-embed-text | N/A | Mid-range | Embeddings, semantic search, comp matching |

### Task Distribution

#### Phase 1: Data Acquisition (Local)
**Node:** Local machine  
**Tasks:**
- Download WA DNR LiDAR (lidarportal.dnr.wa.gov)
- Download Sentinel-2 imagery (ESA Sentinel Hub)
- Download parcel data (Whatcom/Skagit County GIS)
- Download FEMA flood maps (FEMA MSC)
- Download USFWS wetlands data (USFWS)
- Download WA Geological Survey maps (WA GS)

**Storage:** Scratch directory  
**Estimated Time:** 2-4 hours (depends on connection speed)

---

#### Phase 2: Data Preprocessing (Fleet)
**Nodes:** gpu-clmqw54 (.221) — qwen2.5:7b, gemma3:4b  
**Tasks:**
- Format conversion (LAZ → LAS, Shapefile → GeoJSON)
- Coordinate system validation
- Metadata extraction
- Data quality checks
- File organization

**Storage:** Scratch directory  
**Estimated Time:** 1-2 hours  
**Fleet Distribution:**
- **qwen2.5:7b:** Format conversion, batch processing
- **gemma3:4b:** Data validation, metadata extraction

---

#### Phase 3: Spatial Analysis (Fleet)
**Nodes:** gpu-d2jdrn3 (.240) — qwen3.8-27b-64k  
**Tasks:**
- LiDAR processing (DTM, slope analysis, CHM)
- Satellite analysis (NDVI, NDMI, land cover)
- Slope stability analysis (>30% gradient identification)
- Erosion risk assessment (drainage patterns)
- Flood zone analysis (FEMA)
- Wetlands impact assessment (USFWS)
- Volcanic hazard analysis (USGS, Mount Baker)

**Storage:** Repo directory  
**Estimated Time:** 4-8 hours  
**Fleet Distribution:**
- **qwen3.8-27b-64k:** All spatial analysis (complex, requires 64k context)

---

#### Phase 4: Synthesis & Report Generation (Fleet)
**Nodes:** gpu-d2jdrn3 (.240) — qwen3.8-27b-64k  
**Tasks:**
- Risk assessment synthesis
- Hard-stop trigger identification
- Reprice logic calculation
- Pre-offer recommendation
- Intelligence packet generation
- Report writing and formatting

**Storage:** Repo directory  
**Estimated Time:** 2-4 hours  
**Fleet Distribution:**
- **qwen3.8-27b-64k:** All synthesis and report generation (requires 64k context)

---

#### Phase 5: Semantic Search & Comp Matching (Fleet)
**Nodes:** gpu-clmqw54 (.221) — nomic-embed-text  
**Tasks:**
- Document embedding for search
- Semantic similarity analysis
- Comparable sales matching
- Property comp database building

**Storage:** Repo directory  
**Estimated Time:** 1-2 hours  
**Fleet Distribution:**
- **nomic-embed-text:** All embedding and semantic search tasks

---

## 📁 Data Processing Scripts

### Script 1: Data Download Automation
**File:** `scripts/download_baker_lake_data.py`  
**Purpose:** Automate download of all public data sources  
**Fleet:** Local  
**Output:** Raw data in scratch directory

### Script 2: LiDAR Processing
**File:** `scripts/process_lidar.py`  
**Purpose:** Process LiDAR data to extract DTM, slope analysis, CHM  
**Fleet:** gpu-d2jdrn3 (.240)  
**Output:** Derived products in repo directory

### Script 3: Satellite Analysis
**File:** `scripts/analyze_satellite.py`  
**Purpose:** Analyze Sentinel-2 imagery for NDVI, NDMI, land cover  
**Fleet:** gpu-d2jdrn3 (.240)  
**Output:** Derived products in repo directory

### Script 4: Risk Assessment
**File:** `scripts/assess_risks.py`  
**Purpose:** Synthesize all data into risk assessment  
**Fleet:** gpu-d2jdrn3 (.240)  
**Output:** Risk register in repo directory

### Script 5: Intelligence Packet Generation
**File:** `scripts/generate_intelligence_packet.py`  
**Purpose:** Generate pre-offer intelligence packet  
**Fleet:** gpu-d2jdrn3 (.240)  
**Output:** Intelligence packet in repo directory

---

## 🔧 Tools & Dependencies

### Required Software
- **QGIS:** Spatial analysis, LiDAR processing, satellite analysis
- **GRASS GIS:** Advanced spatial analysis
- **Python 3.14:** Data processing automation
- **GDAL:** Raster/vector data processing
- **LASlib:** LiDAR point cloud processing

### Required Python Packages
```python
rasterio  # Raster data processing
geopandas  # Vector data processing
laspy  # LiDAR point cloud processing
numpy  # Numerical computing
pandas  # Data manipulation
shapely  # Geometric operations
scikit-learn  # Machine learning (for classification)
```

---

## 📋 Processing Workflow

### Step 1: Data Acquisition (Local)
```
┌─────────────────────────────────────────────────────────┐
│ 1. Download WA DNR LiDAR                                │
│    - Source: lidarportal.dnr.wa.gov                     │
│    - Format: LAZ (compressed)                           │
│    - Size: 500MB - 2GB                                  │
│    - Storage: scratch/baker-lake-data/lidar/            │
└─────────────────────────────────────────────────────────┘
         ↓
┌─────────────────────────────────────────────────────────┐
│ 2. Download Sentinel-2 Imagery                          │
│    - Source: ESA Sentinel Hub                          │
│    - Format: Multi-band TIFF                            │
│    - Size: 100MB - 500MB                                │
│    - Storage: scratch/baker-lake-data/satellite/        │
└─────────────────────────────────────────────────────────┘
         ↓
┌─────────────────────────────────────────────────────────┐
│ 3. Download Vector Data                                 │
│    - Parcel data (Whatcom/Skagit County GIS)           │
│    - FEMA flood maps                                    │
│    - USFWS wetlands                                     │
│    - WA Geological Survey                               │
│    - Format: Shapefile/GeoJSON                          │
│    - Size: 10MB - 500MB                                 │
│    - Storage: scratch/baker-lake-data/vector/           │
└─────────────────────────────────────────────────────────┘
```

### Step 2: Data Preprocessing (Fleet — gpu-clmqw54)
```
┌─────────────────────────────────────────────────────────┐
│ 1. Format Conversion                                    │
│    - LAZ → LAS (if needed)                              │
│    - Shapefile → GeoJSON (if needed)                    │
│    - Coordinate system validation                       │
│    - Fleet: qwen2.5:7b                                  │
└─────────────────────────────────────────────────────────┘
         ↓
┌─────────────────────────────────────────────────────────┐
│ 2. Data Quality Checks                                  │
│    - Validate file integrity                            │
│    - Check for missing data                             │
│    - Verify coordinate systems                          │
│    - Fleet: gemma3:4b                                   │
└─────────────────────────────────────────────────────────┘
```

### Step 3: Spatial Analysis (Fleet — gpu-d2jdrn3)
```
┌─────────────────────────────────────────────────────────┐
│ 1. LiDAR Processing                                     │
│    - Extract DTM (ground elevation)                     │
│    - Calculate slope (identify >30% gradient)           │
│    - Extract CHM (canopy height model)                  │
│    - Analyze drainage patterns                          │
│    - Fleet: qwen3.8-27b-64k                             │
└─────────────────────────────────────────────────────────┘
         ↓
┌─────────────────────────────────────────────────────────┐
│ 2. Satellite Analysis                                   │
│    - Calculate NDVI (forest health)                     │
│    - Calculate NDMI (moisture stress)                   │
│    - Classify land cover                                │
│    - Detect changes (pest outbreak, fire damage)        │
│    - Fleet: qwen3.8-27b-64k                             │
└─────────────────────────────────────────────────────────┘
         ↓
┌─────────────────────────────────────────────────────────┐
│ 3. Risk Analysis                                        │
│    - Slope stability analysis                           │
│    - Erosion risk assessment                            │
│    - Flood zone analysis                                │
│    - Wetlands impact assessment                         │
│    - Volcanic hazard analysis                           │
│    - Fleet: qwen3.8-27b-64k                             │
└─────────────────────────────────────────────────────────┘
```

### Step 4: Synthesis & Report Generation (Fleet — gpu-d2jdrn3)
```
┌─────────────────────────────────────────────────────────┐
│ 1. Risk Assessment Synthesis                            │
│    - Combine all risk data                              │
│    - Identify hard-stop triggers                        │
│    - Calculate reprice logic                            │
│    - Generate pre-offer recommendation                  │
│    - Fleet: qwen3.8-27b-64k                             │
└─────────────────────────────────────────────────────────┘
         ↓
┌─────────────────────────────────────────────────────────┐
│ 2. Intelligence Packet Generation                       │
│    - Compile all data into intelligence packet          │
│    - Format for delivery                                │
│    - Generate executive summary                         │
│    - Fleet: qwen3.8-27b-64k                             │
└─────────────────────────────────────────────────────────┘
```

### Step 5: Semantic Search & Comp Matching (Fleet — gpu-clmqw54)
```
┌─────────────────────────────────────────────────────────┐
│ 1. Document Embedding                                   │
│    - Embed all documents for search                     │
│    - Build semantic search index                        │
│    - Fleet: nomic-embed-text                            │
└─────────────────────────────────────────────────────────┘
         ↓
┌─────────────────────────────────────────────────────────┐
│ 2. Comp Matching                                        │
│    - Find comparable sales                              │
│    - Calculate similarity scores                        │
│    - Build comp database                                │
│    - Fleet: nomic-embed-text                            │
└─────────────────────────────────────────────────────────┘
```

---

## ✅ Next Steps

1. **Set up directory structure:**
   ```bash
   mkdir -p C:\Users\Ken\AppData\Local\hermes\cache\scratch\baker-lake-data\{lidar,satellite,vector}
   mkdir -p B:\repos\service-as-software-sim\baker-lake-purchase\data\{lidar-derived,satellite-derived,vector-derived,analysis-reports}
   ```

2. **Install required software:**
   - QGIS
   - GRASS GIS
   - Python packages (rasterio, geopandas, laspy, numpy, pandas, shapely, scikit-learn)

3. **Download data:**
   - Run `scripts/download_baker_lake_data.py`
   - Monitor storage usage

4. **Process data:**
   - Run preprocessing scripts on gpu-clmqw54
   - Run spatial analysis scripts on gpu-d2jdrn3
   - Run synthesis scripts on gpu-d2jdrn3

5. **Generate intelligence packet:**
   - Compile all data into intelligence packet
   - Format for delivery
   - Deliver to stakeholder

---

**Status:** Phase 1 Setup Complete  
**Next:** Data acquisition and processing  
**Timeline:** 2-4 weeks (Phase 1 Desktop Analysis)