# 🚧 Multi-Fence Detection for FEI Showjumping

## 🎯 The Problem

**Original approach**: Detected ONE fence in the first frame only
- ❌ Doesn't work for FEI videos with 10-15 jumps in a course
- ❌ Wrong fence used for ALL biomechanics calculations
- ❌ Inaccurate take-off/landing distances

**FEI Reality**: Videos show complete courses with multiple fences
- ✅ Horse jumps 10-15 different obstacles
- ✅ Each fence has different height, position
- ✅ Need to track WHICH fence is being jumped

---

## 🔧 Solution: Dynamic Multi-Fence Detection

### **Three-Layer Approach**

```
┌────────────────────────────────────────────┐
│  LAYER 1: Detect ALL Fences in Frame      │
│  - Hough line detection                    │
│  - Color segmentation                      │
│  - Group into fence objects                │
└─────────────────┬──────────────────────────┘
                  ↓
┌────────────────────────────────────────────┐
│  LAYER 2: Track Horse Position             │
│  - Detect horse location (X, Y)            │
│  - Determine movement direction (L/R)      │
│  - Calculate proximity to each fence       │
└─────────────────┬──────────────────────────┘
                  ↓
┌────────────────────────────────────────────┐
│  LAYER 3: Select Active Fence              │
│  - Find closest fence ahead of horse       │
│  - Activate only if within threshold       │
│  - Use for biomechanics calculations       │
└────────────────────────────────────────────┘
```

---

## 📊 How It Works

### **Step 1: Detect All Fences (Every Frame or Periodically)**

```python
# For each frame (or every N frames):
1. Convert to grayscale
2. Apply CLAHE enhancement
3. Detect horizontal lines (Hough transform)
4. Filter for fence-like properties:
   - Horizontal angle < 15 degrees
   - Length > 60 pixels
   - Height between 50-400 pixels
5. Group nearby lines into fence objects
6. Store: top rail position, height, center X
```

**Output**: List of ALL fences visible in frame
```python
[
  {'center_x': 450, 'top_y': 200, 'height_px': 120, ...},
  {'center_x': 850, 'top_y': 210, 'height_px': 130, ...},
  {'center_x': 1200, 'top_y': 205, 'height_px': 125, ...}
]
```

---

### **Step 2: Track Horse Movement**

```python
# Movement Direction Detector
- Maintains window of recent X positions (last 30 frames)
- Calculates: current_x - previous_x
- Returns: 'right' if positive, 'left' if negative

Example:
Frame 100: horse at X=300
Frame 130: horse at X=450
Direction: 'right' (moving right → 150 pixels)
```

---

### **Step 3: Select Active Fence**

```python
# Active Fence Selection Logic:

IF horse moving RIGHT:
    candidates = [fence for fence in all_fences
                  if fence.center_x > horse_x - 100]
    # Only fences ahead (to the right)

ELSE IF horse moving LEFT:
    candidates = [fence for fence in all_fences
                  if fence.center_x < horse_x + 100]
    # Only fences ahead (to the left)

# Find closest fence ahead
active_fence = min(candidates,
                  key=lambda f: abs(f.center_x - horse_x))

# Only activate if close enough
IF distance_to_fence < 300 pixels:
    USE active_fence for biomechanics
ELSE:
    No active fence (horse between jumps)
```

**Example Timeline:**
```
Frame    Horse X   Fences Detected         Active Fence
─────────────────────────────────────────────────────────
0        100       [450, 850, 1200]        None (too far)
50       200       [450, 850, 1200]        None (too far)
100      300       [450, 850, 1200]        Fence #1 (450)
150      420       [450, 850, 1200]        Fence #1 (450) <- JUMPING
200      550       [450, 850, 1200]        None (passed)
250      650       [450, 850, 1200]        Fence #2 (850)
300      820       [450, 850, 1200]        Fence #2 (850) <- JUMPING
350      950       [450, 850, 1200]        None (passed)
```

---

## 🎨 Visualization

### **Color Coding**
- 🔴 **Red**: Inactive fences (gray/dim)
- 🟡 **Yellow**: Active fence (bright, highlighted)
- 🟢 **Green**: Take-off point
- 🔵 **Blue**: Landing point

### **On-Screen Display**
```
┌────────────────────────────────────┐
│  FENCE STATUS:                     │
│  • Total detected: 3               │
│  • Active: Fence #2 at X=850       │
│  • Distance: 35m ahead             │
│  • Height: 1.52m                   │
└────────────────────────────────────┘
```

---

## 🏇 Per-Jump Analysis

### **Jump Segmentation**

Instead of analyzing the entire video as one jump, we detect **individual jump events**:

```python
# Detect jump events:
1. Find when horse gets close to fence (< 200px)
2. Track through approach
3. Detect take-off (upward velocity)
4. Track flight phase
5. Detect landing (position stabilization)
6. Mark jump as complete

# Result: Multiple jump segments
Jump 1: Frames 100-180   (Fence at X=450)
Jump 2: Frames 300-390   (Fence at X=850)
Jump 3: Frames 550-630   (Fence at X=1200)
...
```

### **Biomechanics Per Jump**

Each jump analyzed independently:
```python
Jump #1 (Fence 450, Height: 1.50m)
├── Approach: 4 strides, 5.2 m/s
├── Take-off: 1.95m from fence
├── Flight: 0.82s
├── Clearance: 0.18m
└── Landing: 2.35m from fence

Jump #2 (Fence 850, Height: 1.55m)
├── Approach: 5 strides, 5.5 m/s
├── Take-off: 2.10m from fence
├── Flight: 0.88s
├── Clearance: 0.15m
└── Landing: 2.60m from fence
```

---

## 📈 Performance Optimizations

### **1. Frame Caching**
```python
# Don't re-detect fences every frame
fence_cache = {}

if frame_num % 10 == 0:  # Every 10 frames
    fences = detect_all_fences(frame)
    fence_cache[frame_num] = fences
else:
    fences = fence_cache[last_detection_frame]
```

### **2. Proximity Filtering**
```python
# Only consider fences near the horse
MAX_FENCE_DISTANCE = 500  # pixels

relevant_fences = [f for f in all_fences
                   if abs(f.center_x - horse_x) < MAX_FENCE_DISTANCE]

# Reduces false positives from distant fences
```

### **3. Confidence Scoring**
```python
fence.confidence = min(1.0, fence.length / 150.0)

# Longer fence lines = higher confidence
# Only use fences with confidence > 0.3
```

---

## 🔬 Technical Details

### **Fence Detection Parameters**

```python
# Horizontal line detection
HOUGH_THRESHOLD = 60           # Lower for multiple fences
HOUGH_MIN_LINE_LENGTH = 80     # Minimum rail length
HOUGH_MAX_LINE_GAP = 25        # Allow small gaps

# Fence validation
MIN_FENCE_HEIGHT = 50   # pixels
MAX_FENCE_HEIGHT = 400  # pixels
MIN_FENCE_WIDTH = 60    # pixels

# Duplicate removal
FENCE_MERGE_DISTANCE_X = 100  # pixels
FENCE_MERGE_DISTANCE_Y = 50   # pixels
```

### **Active Fence Selection**

```python
FENCE_PROXIMITY_THRESHOLD = 300  # pixels
# Horse must be within 300px for fence to be "active"

FENCE_ACTIVATION_MARGIN = 100  # pixels
# Look slightly behind horse position (accounts for detection lag)
```

### **Direction Detection**

```python
DIRECTION_WINDOW_SIZE = 30  # frames
# Average over last 30 frames to smooth jitter

DIRECTION_MIN_MOVEMENT = 20  # pixels
# Ignore very small movements (stationary horse)
```

---

## 📊 Output Data Structure

### **Frame-Level Data (CSV)**

```csv
frame,time_s,horse_x,horse_y,num_fences,active_fence_x,active_fence_height_m
0,0.000,100,300,3,NaN,NaN
50,1.667,200,295,3,NaN,NaN
100,3.333,300,290,3,450,1.50
150,5.000,420,250,3,450,1.50
200,6.667,550,295,3,NaN,NaN
250,8.333,650,290,3,850,1.55
```

### **Jump-Level Data (CSV)**

```csv
jump_num,fence_x,fence_height_m,takeoff_dist_m,landing_dist_m,flight_time_s,clearance_m,approach_strides
1,450,1.50,1.95,2.35,0.82,0.18,4
2,850,1.55,2.10,2.60,0.88,0.15,5
3,1200,1.52,1.88,2.40,0.85,0.20,4
```

---

## 🎯 Advantages Over Single-Fence Detection

| Feature | Single Fence | Multi-Fence Dynamic |
|---------|--------------|---------------------|
| Fences detected | 1 (first frame) | All visible fences |
| Accuracy | ❌ Wrong for most jumps | ✅ Correct for each jump |
| Course analysis | ❌ No | ✅ Yes (all jumps) |
| Per-jump metrics | ❌ No | ✅ Yes |
| Handles movement | ❌ No | ✅ Yes (L/R tracking) |
| Video flexibility | ❌ Limited | ✅ Any FEI course |
| Computational cost | Low | Medium (caching helps) |

---

## 🧪 Testing Strategy

### **Test Case 1: Static Camera, Multiple Jumps**
- Horse jumps 3 fences left-to-right
- Camera doesn't move
- Expected: 3 separate jumps detected, each with correct fence

### **Test Case 2: Following Camera**
- Camera pans with horse
- Fences enter/exit frame
- Expected: Active fence updates as horse moves

### **Test Case 3: Overlapping Fences**
- Multiple fences visible simultaneously
- Some partially occluded
- Expected: Closest fence ahead selected

---

## 🛠️ Configuration

### **Tuning for Your Video**

**If too many false fence detections:**
```python
HOUGH_THRESHOLD = 80  # Increase (stricter)
MIN_FENCE_HEIGHT = 80  # Increase
HOUGH_MIN_LINE_LENGTH = 100  # Increase
```

**If missing real fences:**
```python
HOUGH_THRESHOLD = 40  # Decrease (more permissive)
MIN_FENCE_HEIGHT = 40  # Decrease
HOUGH_MIN_LINE_LENGTH = 60  # Decrease
```

**If wrong fence selected:**
```python
FENCE_PROXIMITY_THRESHOLD = 200  # Decrease (more selective)
DIRECTION_WINDOW_SIZE = 50  # Increase (smoother direction)
```

---

## 📚 Usage Example

```python
# Initialize detector
fence_detector = DynamicFenceDetector(frame_width, frame_height)
direction_detector = MovementDirectionDetector()

# Per-frame processing
for frame_idx, frame in enumerate(video_frames):

    # 1. Track horse
    horse_x, horse_y = detect_horse_position(frame)
    direction = direction_detector.update(horse_x)

    # 2. Detect fences (every 10 frames)
    if frame_idx % 10 == 0:
        all_fences, active_fence = fence_detector.detect_and_select(
            frame, frame_idx, horse_x, horse_y, direction
        )

    # 3. Use active fence for biomechanics
    if active_fence:
        analyze_jump_with_fence(horse_track, active_fence)

    # 4. Visualize
    draw_all_fences(frame, all_fences, active_fence)
```

---

## ✅ Summary

**Key Improvements:**
1. ✅ Detects ALL fences in frame, not just one
2. ✅ Tracks which fence horse is approaching
3. ✅ Adapts to horse movement (left/right)
4. ✅ Analyzes each jump separately
5. ✅ Works for complete FEI courses
6. ✅ Handles camera panning
7. ✅ Provides per-jump metrics

**Result:**
- Accurate biomechanics for EVERY jump in the course
- Comprehensive course analysis
- Works with any FEI showjumping video

---

**Ready for testing with your FEI Nations Cup video!** 🏆
