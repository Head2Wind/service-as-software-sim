# Baker Lake Data Download Guide

**Property:** 45028 Baker Lake Rd, Concrete, WA 98237  
**Date:** 2026-07-05  
**Purpose:** Download all public data sources for Baker Lake property analysis

---

## 📥 Data Sources & Download URLs

### 1. WA DNR LiDAR (HIGH PRIORITY)

**URL:** https://lidarportal.dnr.wa.gov

**Instructions:**
1. Go to https://lidarportal.dnr.wa.gov
2. Click "Explore" or "Download"
3. Search for "Baker Lake" or navigate to Whatcom/Skagit County
4. Select LiDAR data covering the Baker Lake area
5. Choose format: **LAZ (compressed)** to save space
6. Download to: `B:\repos\service-as-software-sim\baker-lake-purchase\raw-data\lidar\`

**Estimated Size:** 500MB - 2GB  
**Format:** LAZ (compressed LAS)  
**Notes:** May require account registration

---

### 2. Sentinel-2 Satellite Imagery (HIGH PRIORITY)

**URL:** https://sentinelhub.github.io

**Instructions:**
1. Go to https://sentinelhub.github.io
2. Sign up for free account or use API
3. Search for "Baker Lake" or coordinates: 48.7°N, 121.7°W
4. Select Sentinel-2 L2A (Surface Reflectance) product
5. Choose date range: Recent imagery (last 6 months)
6. Download to: `B:\repos\service-as-software-sim\baker-lake-purchase\raw-data\satellite\`

**Alternative URLs:**
- **USGS EarthExplorer:** https://earthexplorer.usgs.gov
- **ESA Sentinel Hub:** https://apps.sentinel-hub.com/sentinel-playground/
- **Copernicus Open Access Hub:** https://scihub.copernicus.eu/

**Estimated Size:** 100MB - 500MB  
**Format:** Multi-band TIFF (10m, 20m, 60m resolution)  
**Notes:** Use Sentinel Hub API for automated download

---

### 3. County Parcel Data (MEDIUM PRIORITY)

**Whatcom County GIS:**
- **URL:** https://www.whatcomcounty.us/1999/GIS
- **Instructions:**
  1. Go to https://www.whatcomcounty.us/1999/GIS
  2. Look for "Parcel Data" or "Property Information"
  3. Download parcel shapefile for Baker Lake area
  4. Save to: `B:\repos\service-as-software-sim\baker-lake-purchase\raw-data\vector\`

**Skagit County GIS:**
- **URL:** https://www.skagitcounty.net/Departments/InformationServices/GIS/default.htm
- **Instructions:**
  1. Go to https://www.skagitcounty.net/Departments/InformationServices/GIS/default.htm
  2. Look for "Parcel Data" or "GIS Data"
  3. Download parcel shapefile for Baker Lake area
  4. Save to: `B:\repos\service-as-software-sim\baker-lake-purchase\raw-data\vector\`

**Estimated Size:** 10MB - 50MB  
**Format:** Shapefile or GeoJSON  
**Notes:** Baker Lake may span both counties

---

### 4. FEMA Flood Insurance Rate Maps (MEDIUM PRIORITY)

**URL:** https://msc.fema.gov/portal/home

**Instructions:**
1. Go to https://msc.fema.gov/portal/home
2. Search for "Baker Lake" or use coordinates: 48.7°N, 121.7°W
3. Select FEMA Flood Insurance Rate Map (FIRM) panel
4. Download flood zone data (Shapefile or GeoTIFF)
5. Save to: `B:\repos\service-as-software-sim\baker-lake-purchase\raw-data\vector\`

**Estimated Size:** 50MB - 200MB  
**Format:** Shapefile or GeoTIFF  
**Notes:** Look for flood zone designation (Zone A, V, X, etc.)

---

### 5. USFWS National Wetlands Inventory (MEDIUM PRIORITY)

**URL:** https://www.fws.gov/wetlands/data/mapper.html

**Instructions:**
1. Go to https://www.fws.gov/wetlands/data/mapper.html
2. Navigate to Baker Lake area (48.7°N, 121.7°W)
3. Click "Download" or "Export"
4. Select format: Shapefile
5. Download to: `B:\repos\service-as-software-sim\baker-lake-purchase\raw-data\vector\`

**Alternative URL:**
- **USFWS Data Download:** https://www.fws.gov/wetlands/data/Download.html

**Estimated Size:** 50MB - 200MB  
**Format:** Shapefile  
**Notes:** Look for wetland boundaries and types

---

### 6. WA Geological Survey Maps (MEDIUM PRIORITY)

**URL:** https://dnr.wa.gov/washington-geological-survey

**Instructions:**
1. Go to https://dnr.wa.gov/washington-geological-survey
2. Look for "Geologic Maps" or "Data Downloads"
3. Search for "Baker Lake" or "Whatcom County"
4. Download geologic maps, landslide susceptibility maps
5. Save to: `B:\repos\service-as-software-sim\baker-lake-purchase\raw-data\vector\`

**Alternative URLs:**
- **WA DNR Geology:** https://dnr.wa.gov/washington-geological-survey/geology-data
- **USGS Geology:** https://www.usgs.gov/products/data

**Estimated Size:** 100MB - 500MB  
**Format:** Shapefile or GeoTIFF  
**Notes:** Look for landslide susceptibility, soil types, bedrock geology

---

## 📁 Data Storage Locations

All data should be stored in the following directories on the B drive:

```
B:\repos\service-as-software-sim\baker-lake-purchase\raw-data\
├── lidar\          # WA DNR LiDAR data (LAZ format)
├── satellite\      # Sentinel-2 imagery (TIFF format)
└── vector\         # Parcel, flood, wetlands, geology (Shapefile/GeoJSON)
```

**Processed data** will be stored in:
```
B:\repos\service-as-software-sim\baker-lake-purchase\data\
├── lidar-derived\      # DTM, slope analysis, CHM
├── satellite-derived\  # NDVI, NDMI, land cover
├── vector-derived\     # Processed vector data
└── analysis-reports\   # Final analysis reports
```

---

## ✅ Download Checklist

- [ ] WA DNR LiDAR (HIGH PRIORITY)
- [ ] Sentinel-2 Satellite Imagery (HIGH PRIORITY)
- [ ] County Parcel Data - Whatcom County (MEDIUM PRIORITY)
- [ ] County Parcel Data - Skagit County (MEDIUM PRIORITY)
- [ ] FEMA Flood Maps (MEDIUM PRIORITY)
- [ ] USFWS Wetlands (MEDIUM PRIORITY)
- [ ] WA Geological Survey Maps (MEDIUM PRIORITY)

---

## 🔧 After Downloading

Once you've downloaded all the data, let me know and I'll:

1. **Process LiDAR data:**
   - Extract Digital Terrain Model (DTM)
   - Calculate slope analysis (identify >30% gradient)
   - Extract Canopy Height Model (CHM)
   - Analyze drainage patterns

2. **Analyze satellite imagery:**
   - Calculate NDVI (Normalized Difference Vegetation Index)
   - Calculate NDMI (Normalized Difference Moisture Index)
   - Classify land cover
   - Detect changes (pest outbreak, fire damage)

3. **Analyze vector data:**
   - Slope stability analysis
   - Erosion risk assessment
   - Flood zone analysis
   - Wetlands impact assessment
   - Volcanic hazard analysis

4. **Synthesize intelligence packet:**
   - Risk register
   - Hard-stop triggers
   - Reprice logic
   - Pre-offer recommendation

---

## 📞 Need Help?

If you have trouble downloading any of these datasets, let me know and I can:
- Provide alternative download sources
- Help with specific download instructions
- Attempt automated downloads (may require API credentials)

---

**Status:** Ready for data download  
**Next Step:** Download data and place in appropriate directories  
**Timeline:** 2-4 hours (depends on connection speed and data availability)