# 🏆 Advanced FEI Horse Showjumping Biomechanics Analysis

**Professional biomechanics analysis system for FEI showjumping competitions using state-of-the-art computer vision and AI.**

## 🎯 Features

### **Advanced AI Models**
- **YOLOv8x** - Most accurate YOLO detection model (192M parameters)
- **YOLOv8x-pose** - Advanced pose estimation for precise hoof tracking
- Multi-method consensus fence detection for maximum accuracy

### **Comprehensive Biomechanics Analysis**

#### 🦓 **Stride Analysis**
- Automatic stride detection and counting
- Stride distance (meters)
- Stride time (seconds)
- Stride velocity (m/s)
- Rhythm consistency analysis

#### 🏃 **Approach Phase**
- Number of strides before jump
- Approach velocity
- Rhythm consistency (standard deviation)
- Distance to fence tracking

#### 🚀 **Jump Metrics**
- **Take-off distance** from fence center (compared to ideal: 2.0m)
- **Landing distance** from fence (compared to ideal: 2.5m)
- **Flight time** (seconds in air)
- **Clearance height** over obstacle
- **Take-off angle** (degrees)

#### 🚧 **Obstacle Detection**
- Vertical fence height (ground to top rail)
- Multi-method detection (Hough lines, color segmentation, edge detection)
- Vertical post detection
- Confidence scoring

### **Professional Outputs**
- 📹 **Annotated video** with color-coded overlays:
  - 🟢 Green: Take-off point
  - 🔵 Blue: Landing point
  - 🟡 Yellow: Stride markers
  - 🟣 Magenta: Flight trajectory
  - 🔴 Red: Fence/obstacle

- 📄 **PDF Report** with:
  - Executive summary table
  - Professional coaching feedback
  - Performance assessment
  - Comparison to FEI standards

- 📊 **CSV Data Files**:
  - Stride-by-stride metrics
  - Frame-by-frame tracking data

---

## 🚀 Quick Start

### **1. Installation**

```bash
# Clone or navigate to directory
cd /home/user/physiocare-mardan-web

# Install Python dependencies
pip install -r requirements_biomechanics.txt

# Make download script executable
chmod +x download_fei_video.sh
```

### **2. Download FEI Video**

```bash
# Automatic download from YouTube
./download_fei_video.sh
```

Or download manually:
- URL: https://youtu.be/zFoEkASQNu0
- Save as: `vid/fei_showjumping_uk.mp4`

### **3. Run Analysis**

```bash
python horse_jump_biomechanics_advanced.py
```

---

## 📐 Calibration Guide

The script uses **intelligent interactive calibration** for accurate measurements.

### **Recommended Calibration References**

For FEI showjumping videos, use these standard measurements:

#### **Option 1: Fence Height (BEST for single camera)**
- Click from ground level to top of rail
- FEI heights:
  - Grand Prix: 1.50m - 1.60m
  - Nations Cup: 1.40m - 1.60m
  - CSI4*/CSI5*: 1.45m - 1.60m

#### **Option 2: Post/Wing Spacing**
- Click between vertical posts
- Standard widths:
  - Vertical jump: 1.00m - 1.50m
  - Oxer (spread): 1.20m - 2.00m

#### **Option 3: Arena Markers**
- Standard dressage arena: 20m x 60m
- Letter spacing: typically 6m

### **Calibration Tips**
✅ Choose longest visible horizontal distance
✅ Use foreground objects (less perspective distortion)
✅ Fence height is most reliable for side-view videos
✅ Verify: estimated fence height should be 1.0m - 1.8m

---

## 🎬 Video Requirements

### **Ideal Video Characteristics**
- **Angle**: Side view (perpendicular to jump direction)
- **Resolution**: 1080p or higher
- **Frame rate**: 30fps minimum (60fps preferred)
- **Lighting**: Clear, consistent lighting
- **Coverage**: Full jump approach, take-off, flight, and landing visible

### **Supported Sources**
- FEI TV recordings
- Professional competition footage
- Training session videos
- GoPro/action camera footage

---

## 📊 Output Files

After analysis, you'll get:

```
vid/
├── fei_annotated_advanced.mp4      # Annotated video with overlays
├── fei_biomechanics_report.pdf     # Professional PDF report
├── fei_stride_metrics.csv          # Stride-by-stride data
└── fei_frame_by_frame.csv          # Frame-level tracking data
```

---

## 🎯 Understanding the Results

### **Stride Metrics**
- **Distance**: Typical canter stride = 3.0m - 3.5m
- **Velocity**: Competition pace = 4.0m/s - 6.0m/s
- **Rhythm**: Consistency (std dev) < 0.10s = excellent

### **Take-off Distance**
- **Ideal**: ~2.0m from fence center
- **Acceptable**: 1.7m - 2.3m
- **Too close**: < 1.5m (risk of hitting fence)
- **Too far**: > 2.5m (may indicate hesitation)

### **Landing Distance**
- **Ideal**: ~2.5m from fence center
- **Good**: 2.2m - 2.8m
- **Short**: < 2.0m (may indicate poor bascule)
- **Long**: > 3.0m (flat jump or strong push)

### **Clearance**
- **Safe**: ≥ 0.15m above top rail
- **Tight**: 0.05m - 0.15m (acceptable but risky)
- **Critical**: < 0.05m (high risk of fault)

### **Approach**
- **Rhythm**: Consistent stride times (low std dev)
- **Pace**: Appropriate velocity for fence height
- **Adjustability**: Ability to lengthen/shorten strides

---

## 🔧 Advanced Configuration

Edit these parameters in `horse_jump_biomechanics_advanced.py`:

```python
# Detection models
MODEL_DET = "yolov8x.pt"      # Options: yolov8n/s/m/l/x, yolov11x
MODEL_POSE = "yolov8x-pose.pt"

# Signal processing
SAVGOL_WINDOW = 15            # Smoothing window (larger = smoother)
GAUSSIAN_SIGMA = 2.0          # Gaussian smoothing strength

# Stride detection
STRIDE_PROMINENCE = 8.0       # Minimum peak prominence
MIN_STRIDE_DISTANCE_SEC = 0.25  # Minimum time between strides

# Biomechanics standards
IDEAL_TAKEOFF_DISTANCE_M = 2.0
IDEAL_LANDING_DISTANCE_M = 2.5

# Approach analysis
APPROACH_FRAMES = 90          # Frames to analyze before jump
```

---

## 🎥 Frame-by-Frame Analysis

The system performs detailed analysis:

1. **Detection Phase**
   - Horse and rider detection
   - Fence/obstacle identification
   - Vertical post detection

2. **Tracking Phase**
   - Hoof position tracking (pose estimation or bbox center)
   - Trajectory smoothing (Savitzky-Golay + Gaussian)
   - Velocity and acceleration calculation

3. **Stride Detection**
   - Vertical motion peak detection
   - Velocity-based validation
   - Rhythm analysis

4. **Jump Event Detection**
   - Take-off: strong upward acceleration
   - Flight: continuous upward then downward motion
   - Landing: deceleration and position stabilization

5. **Approach Analysis**
   - Count strides in approach window
   - Calculate rhythm consistency
   - Measure approach velocity

---

## 📈 Performance Optimization

### **For Faster Processing**
```python
# Use smaller models
MODEL_DET = "yolov8m.pt"  # Medium model (faster)
MODEL_POSE = "yolov8m-pose.pt"

# Reduce video resolution
# Or process every Nth frame for preview
```

### **For Maximum Accuracy**
```python
# Use largest models (current default)
MODEL_DET = "yolov8x.pt"  # Extra-large (most accurate)

# Increase smoothing
SAVGOL_WINDOW = 21
GAUSSIAN_SIGMA = 3.0
```

---

## 🧪 Testing with FEI Video

The included example video features:
- **Event**: FEI Jumping Nations Cup™ 2019 Final
- **Quality**: Professional broadcast (1080p)
- **Angle**: Perfect side view
- **Lighting**: Stadium lighting (excellent)
- **Content**: Multiple horses, multiple jumps

Perfect for testing the system!

---

## 🐛 Troubleshooting

### **"Cannot open video"**
- Check file path: `vid/fei_showjumping_uk.mp4`
- Verify video format (MP4 recommended)
- Try re-downloading

### **"Insufficient tracking data"**
- Video quality may be too low
- Try different detection confidence threshold
- Ensure horse is clearly visible

### **"Fence not detected"**
- Use manual calibration with any known distance
- Ensure fence is visible in first frame
- Try adjusting `HOUGH_THRESHOLD` parameter

### **Inaccurate measurements**
- Re-calibrate with longer reference distance
- Use horizontal references (avoid perspective distortion)
- Verify calibration with fence height estimate

### **Model download errors**
- Models auto-download on first run
- May take 5-10 minutes for YOLOv8x
- Ensure internet connection

---

## 📚 Technical Details

### **Fence Detection Algorithm**

Uses **multi-method consensus**:

1. **Horizontal Line Detection**
   - Morphological operations (top-hat transform)
   - Canny edge detection
   - Hough line transform

2. **Color-Based Segmentation**
   - HSV color space analysis
   - White pole detection
   - Contour analysis

3. **Vertical Post Detection**
   - Sobel edge detection (X-direction)
   - Vertical line filtering
   - Alignment verification

4. **Consensus & Validation**
   - Cross-method verification
   - Confidence scoring
   - Ground plane estimation

### **Tracking Algorithm**

```
Raw detections → Keypoint extraction → Smoothing → Biomechanics
                       ↓
              (Savitzky-Golay filter)
                       ↓
               (Gaussian smoothing)
                       ↓
            (Velocity/acceleration)
                       ↓
              (Event detection)
```

### **Stride Detection**

- Inverted Y-coordinate peak detection
- Prominence threshold filtering
- Minimum distance enforcement
- Velocity-based validation

### **Jump Event Detection**

**Take-off**:
- Criterion: `vy < -50` and `ay < -20`
- Searches entire trajectory

**Landing**:
- Criterion: `-10 < vy < 30` and `std(y_window) < 15`
- Searches 0.3s - 2.5s after take-off

---

## 🎓 Use Cases

- **Professional Coaching**: Analyze rider and horse performance
- **Veterinary Assessment**: Identify gait abnormalities or lameness
- **Course Design**: Optimize fence placement and spacing
- **Training Analysis**: Track progress over time
- **Competition Review**: Post-event performance analysis
- **Research**: Biomechanics studies and publications

---

## 📄 Citation

If you use this system in research or publications:

```
Advanced FEI Horse Showjumping Biomechanics Analysis
Computer Vision & AI-based Performance Analysis System
YOLOv8x Detection + Multi-Method Fence Detection
2024
```

---

## 🤝 Support

For issues or questions:
1. Check troubleshooting section
2. Verify video quality and format
3. Review calibration procedure
4. Check model installation

---

## 📋 Requirements Summary

- Python 3.8+
- OpenCV 4.8+
- Ultralytics (YOLOv8)
- NumPy, SciPy, Pandas
- ReportLab (PDF generation)
- 8GB+ RAM recommended
- GPU optional (faster processing)

---

## ✨ Key Improvements Over Basic Scripts

✅ **YOLOv8x models** (vs YOLOv8n) - 3x more accurate
✅ **Multi-method fence detection** - robust to varying conditions
✅ **Vertical fence span** - accurate ground-to-rail measurement
✅ **Approach phase analysis** - pre-jump stride rhythm
✅ **Professional overlays** - color-coded visual feedback
✅ **Intelligent calibration** - smart suggestions based on detection
✅ **Frame-by-frame CSV** - detailed tracking export
✅ **Coaching feedback** - actionable insights in PDF
✅ **FEI standards** - comparisons to competition benchmarks

---

## 🚀 Ready to Analyze!

```bash
# Download video
./download_fei_video.sh

# Run analysis
python horse_jump_biomechanics_advanced.py

# Review results
# - vid/fei_annotated_advanced.mp4
# - vid/fei_biomechanics_report.pdf
# - vid/fei_stride_metrics.csv
```

**Good luck with your analysis!** 🏇
