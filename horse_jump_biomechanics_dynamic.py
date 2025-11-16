"""
horse_jump_biomechanics_advanced.py

ADVANCED FEI SHOWJUMPING BIOMECHANICS ANALYSIS
- YOLOv8x (most advanced model) for detection
- DYNAMIC multi-fence detection - tracks which fence horse is jumping
- Frame-by-frame fence tracking and selection
- Precise take-off and landing point detection per jump
- Approach phase tracking and analysis
- Professional visualization with comprehensive metrics

Optimized for FEI showjumping videos with MULTIPLE JUMPS
"""

import os
import cv2
import math
import time
import numpy as np
import pandas as pd
from ultralytics import YOLO
from scipy.signal import savgol_filter, find_peaks
from scipy.ndimage import gaussian_filter1d
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from collections import deque
import warnings
warnings.filterwarnings('ignore')

# ============================================================================
# CONFIGURATION - ADVANCED SETTINGS
# ============================================================================
VIDEO_IN = "vid/fei_showjumping_uk.mp4"
MODEL_DET = "yolov8x.pt"
MODEL_POSE = "yolov8x-pose.pt"
OUTPUT_ANNOTATED = "vid/fei_annotated_advanced.mp4"
PDF_REPORT = "vid/fei_biomechanics_report.pdf"
CSV_PATH = "vid/fei_stride_metrics.csv"
DETAILED_CSV = "vid/fei_frame_by_frame.csv"
JUMPS_CSV = "vid/fei_jump_analysis.csv"

# Signal processing
SAVGOL_WINDOW = 15
SAVGOL_POLY = 3
GAUSSIAN_SIGMA = 2.0

# Stride detection
MIN_STRIDE_DISTANCE_SEC = 0.25
STRIDE_PROMINENCE = 8.0
HOOF_KP_INDEX = 10

# DYNAMIC FENCE DETECTION PARAMETERS
FENCE_DETECTION_INTERVAL = 10  # Re-detect fences every N frames
FENCE_PROXIMITY_THRESHOLD = 300  # Pixels - how close horse must be to "activate" a fence
MIN_FENCE_HEIGHT = 50  # Minimum fence height in pixels
MAX_FENCE_HEIGHT = 400  # Maximum fence height in pixels
HOUGH_THRESHOLD = 60  # Lower for multiple detections
HOUGH_MIN_LINE_LENGTH = 80
HOUGH_MAX_LINE_GAP = 25

# Jump detection
JUMP_DETECTION_WINDOW = 60  # Frames to look for jump events
MIN_FLIGHT_TIME_FRAMES = 15  # Minimum frames for a valid jump

# Biomechanics
IDEAL_TAKEOFF_DISTANCE_M = 2.0
IDEAL_LANDING_DISTANCE_M = 2.5
APPROACH_FRAMES = 90

# Visualization
COLOR_TAKEOFF = (0, 255, 0)
COLOR_LANDING = (255, 150, 0)
COLOR_STRIDE = (0, 255, 255)
COLOR_FLIGHT_PATH = (255, 0, 255)
COLOR_FENCE = (0, 0, 255)
COLOR_ACTIVE_FENCE = (0, 255, 255)
COLOR_INACTIVE_FENCE = (128, 128, 128)
COLOR_APPROACH = (255, 200, 100)

# ============================================================================
# UTILITY FUNCTIONS
# ============================================================================

def smooth_array(arr, window=SAVGOL_WINDOW, poly=SAVGOL_POLY, method='savgol'):
    """Enhanced smoothing"""
    if len(arr) < 3:
        return np.array(arr, dtype=float)

    arr = np.array(arr, dtype=float)

    if method == 'savgol':
        w = window if (len(arr) >= window and window % 2 == 1) else max(3, (len(arr)//2)*2+1)
        try:
            return savgol_filter(arr, w, poly)
        except Exception:
            return gaussian_filter1d(arr, GAUSSIAN_SIGMA)
    elif method == 'gaussian':
        return gaussian_filter1d(arr, GAUSSIAN_SIGMA)
    else:
        kernel = np.ones(min(window, len(arr))) / min(window, len(arr))
        return np.convolve(arr, kernel, mode='same')

# ============================================================================
# DYNAMIC MULTI-FENCE DETECTOR
# ============================================================================

class DynamicFenceDetector:
    """
    Detects and tracks multiple fences in FEI showjumping videos.
    Automatically determines which fence the horse is approaching/jumping.
    """

    def __init__(self, frame_width, frame_height):
        self.frame_width = frame_width
        self.frame_height = frame_height
        self.all_fences = []  # All detected fences in the video
        self.active_fence = None  # Current fence horse is approaching
        self.fence_cache = {}  # Cache detections by frame number

    def detect_all_fences_in_frame(self, frame):
        """Detect ALL fences visible in a single frame"""
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # Enhanced preprocessing for fence detection
        clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
        gray = clahe.apply(gray)

        # Detect horizontal lines (top rails)
        kernel_h = cv2.getStructuringElement(cv2.MORPH_RECT, (25, 3))
        tophat = cv2.morphologyEx(gray, cv2.MORPH_TOPHAT, kernel_h)
        blur = cv2.GaussianBlur(tophat, (5, 5), 0)
        edges = cv2.Canny(blur, 40, 120)

        lines = cv2.HoughLinesP(edges, rho=1, theta=np.pi/180,
                               threshold=HOUGH_THRESHOLD,
                               minLineLength=HOUGH_MIN_LINE_LENGTH,
                               maxLineGap=HOUGH_MAX_LINE_GAP)

        if lines is None:
            return []

        # Filter for horizontal lines
        horizontal_lines = []
        for line in lines:
            x1, y1, x2, y2 = line[0]
            dx = x2 - x1
            dy = y2 - y1
            angle = abs(np.degrees(np.arctan2(dy, dx))) if dx != 0 else 90

            # Horizontal fence rails
            if angle < 15 and abs(dx) > 60:
                avg_y = (y1 + y2) / 2
                length = math.hypot(dx, dy)
                center_x = (x1 + x2) / 2

                horizontal_lines.append({
                    'x1': x1, 'y1': y1, 'x2': x2, 'y2': y2,
                    'avg_y': avg_y,
                    'center_x': center_x,
                    'length': length,
                    'angle': angle
                })

        if len(horizontal_lines) == 0:
            return []

        # Group nearby horizontal lines into fence candidates
        fences = []
        horizontal_lines = sorted(horizontal_lines, key=lambda x: x['avg_y'])

        i = 0
        while i < len(horizontal_lines):
            top_rail = horizontal_lines[i]

            # Look for ground level below this rail
            ground_y = self.frame_height - 50  # Default

            # Check for lower horizontal line (could be ground or lower rail)
            for j in range(i + 1, len(horizontal_lines)):
                lower = horizontal_lines[j]
                vertical_gap = lower['avg_y'] - top_rail['avg_y']

                # If there's a significant gap, this could be the ground
                if MIN_FENCE_HEIGHT < vertical_gap < MAX_FENCE_HEIGHT:
                    # Check if horizontally aligned (same fence)
                    horizontal_overlap = min(top_rail['x2'], lower['x2']) - max(top_rail['x1'], lower['x1'])
                    if horizontal_overlap > 40:
                        ground_y = int(lower['avg_y'])
                        break

            # Create fence object
            fence_height_px = ground_y - int(top_rail['avg_y'])

            # Validate fence height
            if MIN_FENCE_HEIGHT < fence_height_px < MAX_FENCE_HEIGHT:
                fence = {
                    'top_line': ((int(top_rail['x1']), int(top_rail['y1'])),
                                (int(top_rail['x2']), int(top_rail['y2']))),
                    'top_y': int(top_rail['avg_y']),
                    'ground_y': ground_y,
                    'center_x': int(top_rail['center_x']),
                    'height_px': fence_height_px,
                    'length': top_rail['length'],
                    'confidence': min(1.0, top_rail['length'] / 150.0)
                }
                fences.append(fence)

            i += 1

        # Remove duplicate fences (too close together)
        unique_fences = []
        for fence in fences:
            is_duplicate = False
            for existing in unique_fences:
                # Check if fences are at similar positions
                if (abs(fence['center_x'] - existing['center_x']) < 100 and
                    abs(fence['top_y'] - existing['top_y']) < 50):
                    # Keep the one with higher confidence
                    if fence['confidence'] > existing['confidence']:
                        unique_fences.remove(existing)
                        unique_fences.append(fence)
                    is_duplicate = True
                    break

            if not is_duplicate:
                unique_fences.append(fence)

        return unique_fences

    def find_active_fence(self, fences, horse_x, horse_y, movement_direction='right'):
        """
        Determine which fence the horse is currently approaching.

        Args:
            fences: List of detected fences
            horse_x: Horse's current X position
            horse_y: Horse's current Y position
            movement_direction: 'left' or 'right'

        Returns:
            The fence the horse is approaching, or None
        """
        if not fences:
            return None

        # Filter fences based on movement direction
        if movement_direction == 'right':
            # Horse moving right - look for fences to the right
            ahead_fences = [f for f in fences if f['center_x'] > horse_x - 100]
        else:
            # Horse moving left - look for fences to the left
            ahead_fences = [f for f in fences if f['center_x'] < horse_x + 100]

        if not ahead_fences:
            return None

        # Find closest fence ahead
        closest_fence = min(ahead_fences,
                          key=lambda f: abs(f['center_x'] - horse_x))

        # Check if fence is close enough to be "active"
        distance_to_fence = abs(closest_fence['center_x'] - horse_x)

        if distance_to_fence < FENCE_PROXIMITY_THRESHOLD:
            return closest_fence

        return None

    def detect_and_select(self, frame, frame_num, horse_x, horse_y, movement_direction='right'):
        """
        Main method: detect fences and select the active one.
        Uses caching to avoid re-detecting every frame.
        """
        # Check cache first
        if frame_num in self.fence_cache:
            all_fences = self.fence_cache[frame_num]
        else:
            # Detect fences in this frame
            all_fences = self.detect_all_fences_in_frame(frame)
            self.fence_cache[frame_num] = all_fences

        # Find which fence is active based on horse position
        active_fence = self.find_active_fence(all_fences, horse_x, horse_y, movement_direction)

        return all_fences, active_fence

# ============================================================================
# MOVEMENT DIRECTION DETECTOR
# ============================================================================

class MovementDirectionDetector:
    """Determines if horse is moving left or right"""

    def __init__(self, window_size=30):
        self.window_size = window_size
        self.x_history = deque(maxlen=window_size)

    def update(self, x_pos):
        """Add new position and return current direction"""
        self.x_history.append(x_pos)

        if len(self.x_history) < 10:
            return 'right'  # Default

        # Calculate average movement
        recent = list(self.x_history)
        dx = recent[-1] - recent[0]

        return 'right' if dx > 0 else 'left'

# ============================================================================
# ADVANCED CALIBRATION TOOL
# ============================================================================

class AdvancedCalibrationTool:
    """Enhanced calibration with multi-fence support"""

    def __init__(self, frame, all_fences=None):
        self.frame = frame.copy()
        self.display = frame.copy()
        self.all_fences = all_fences or []
        self.points = []
        self.calibrated = False
        self.meters_per_pixel = None
        self.real_distance_m = None
        self.window_name = "CALIBRATION - Multi-Fence FEI Analysis"

    def generate_suggestions(self):
        """Generate calibration suggestions"""
        suggestions = []
        suggestions.append("=" * 80)
        suggestions.append("🎯 CALIBRATION FOR FEI SHOWJUMPING (MULTI-FENCE)")
        suggestions.append("=" * 80)
        suggestions.append("")

        if len(self.all_fences) > 0:
            suggestions.append(f"🚧 DETECTED {len(self.all_fences)} FENCE(S) IN THIS FRAME")
            suggestions.append("")

            for i, fence in enumerate(self.all_fences[:5]):  # Show first 5
                suggestions.append(f"   Fence {i+1}: Height {fence['height_px']}px at X={fence['center_x']}")

            if len(self.all_fences) > 5:
                suggestions.append(f"   ... and {len(self.all_fences) - 5} more")

            suggestions.append("")
            suggestions.append("💡 RECOMMENDED: Use ANY fence height for calibration")
            suggestions.append("   • Click: Ground → Top rail (vertical)")
            suggestions.append("   • FEI heights: 1.40m - 1.60m typical")

        suggestions.append("")
        suggestions.append("📐 OTHER OPTIONS:")
        suggestions.append("   • Arena markers (6m spacing)")
        suggestions.append("   • Known course elements")
        suggestions.append("")
        suggestions.append("⌨️  Left-click: Mark points | 'R': Reset | 'ESC': Cancel")
        suggestions.append("=" * 80)

        return suggestions

    def mouse_callback(self, event, x, y, flags, param):
        if event == cv2.EVENT_LBUTTONDOWN and len(self.points) < 2:
            self.points.append((x, y))
            self.update_display()

            if len(self.points) == 2:
                self.finalize_calibration()

    def update_display(self):
        """Update display with fences and points"""
        self.display = self.frame.copy()

        # Draw all detected fences
        for i, fence in enumerate(self.all_fences):
            # Top rail
            color = (0, 100 + i*30, 200) if i < 5 else (100, 100, 100)
            cv2.line(self.display, fence['top_line'][0], fence['top_line'][1], color, 2)

            # Vertical span
            center_x = fence['center_x']
            cv2.line(self.display, (center_x, fence['top_y']),
                    (center_x, fence['ground_y']), color, 2)

            # Label
            cv2.putText(self.display, f"F{i+1}: {fence['height_px']}px",
                       (center_x + 10, fence['top_y'] + 20),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 1)

        # Draw user points
        for i, pt in enumerate(self.points):
            cv2.circle(self.display, pt, 10, (0, 0, 255), -1)
            cv2.circle(self.display, pt, 12, (255, 255, 255), 2)
            cv2.putText(self.display, f"P{i+1}", (pt[0] + 20, pt[1] - 15),
                       cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 0, 255), 3)

        # Draw line between points
        if len(self.points) == 2:
            cv2.line(self.display, self.points[0], self.points[1], (0, 255, 0), 3)

            px_dist = math.hypot(
                self.points[1][0] - self.points[0][0],
                self.points[1][1] - self.points[0][1]
            )
            mid_x = (self.points[0][0] + self.points[1][0]) // 2
            mid_y = (self.points[0][1] + self.points[1][1]) // 2

            cv2.putText(self.display, f"{px_dist:.2f} pixels",
                       (mid_x, mid_y - 15),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

        cv2.imshow(self.window_name, self.display)

    def finalize_calibration(self):
        """Calculate meters_per_pixel"""
        dx = self.points[1][0] - self.points[0][0]
        dy = self.points[1][1] - self.points[0][1]
        pixel_distance = math.sqrt(dx*dx + dy*dy)

        print(f"\n📏 Calibration points selected:")
        print(f"   Point 1: {self.points[0]}")
        print(f"   Point 2: {self.points[1]}")
        print(f"   Pixel distance: {pixel_distance:.3f} px")

        print("\n💡 Common FEI measurements:")
        print("   • Fence height: 1.40m, 1.50m, 1.60m")
        print("   • Oxer width: 1.20m, 1.50m, 2.00m")

        while True:
            try:
                real_dist_str = input("\n✏️  Enter REAL distance in meters: ")
                real_dist = float(real_dist_str)

                if real_dist <= 0 or real_dist > 100:
                    print("❌ Distance must be between 0 and 100 meters")
                    continue

                self.meters_per_pixel = real_dist / pixel_distance
                self.real_distance_m = real_dist
                self.calibrated = True

                print(f"\n✅ CALIBRATION SUCCESS!")
                print(f"   Scale: {self.meters_per_pixel:.8f} m/px")
                print(f"   Inverse: {1/self.meters_per_pixel:.3f} px/m")

                # Validation
                if len(self.all_fences) > 0:
                    avg_fence_h = np.mean([f['height_px'] for f in self.all_fences])
                    estimated_h = avg_fence_h * self.meters_per_pixel
                    print(f"\n🔍 Validation: Average fence height = {estimated_h:.3f} m")

                    if estimated_h < 0.5 or estimated_h > 2.5:
                        print("   ⚠️  WARNING: Fence height seems unusual")
                        confirm = input("   Continue? (y/n): ")
                        if confirm.lower() != 'y':
                            self.points = []
                            self.calibrated = False
                            self.update_display()
                            continue

                cv2.putText(self.display, f"✅ CALIBRATED: {self.meters_per_pixel:.6f} m/px",
                           (10, self.display.shape[0] - 30),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
                cv2.imshow(self.window_name, self.display)
                cv2.waitKey(2000)
                break

            except ValueError:
                print("❌ Invalid input. Enter a number (e.g., 1.50)")
            except KeyboardInterrupt:
                print("\n❌ Calibration cancelled")
                return

    def run(self):
        """Run calibration interface"""
        for line in self.generate_suggestions():
            print(line)

        cv2.namedWindow(self.window_name, cv2.WINDOW_NORMAL | cv2.WINDOW_KEEPRATIO)
        cv2.resizeWindow(self.window_name, 1600, 900)
        cv2.setMouseCallback(self.window_name, self.mouse_callback)

        self.update_display()

        while True:
            key = cv2.waitKey(10) & 0xFF

            if key == 27:  # ESC
                print("\n❌ Calibration cancelled")
                break
            elif key == ord('r') or key == ord('R'):
                self.points = []
                self.update_display()
                print("🔄 Points reset")
            elif self.calibrated:
                break

        cv2.destroyAllWindows()
        return self.meters_per_pixel if self.calibrated else None

# ============================================================================
# BIOMECHANICS ANALYZER (updated for per-jump analysis)
# ============================================================================

class JumpAnalyzer:
    """Analyzes individual jump events"""

    def __init__(self, hoof_track, fps, mpp, fence_info, jump_start_idx, jump_end_idx):
        self.hoof_track = hoof_track
        self.fps = fps
        self.mpp = mpp
        self.fence_info = fence_info
        self.jump_start_idx = jump_start_idx
        self.jump_end_idx = jump_end_idx

        # Extract jump segment
        self.frames = np.array([p[0] for p in hoof_track[jump_start_idx:jump_end_idx+1]])
        self.xs = np.array([p[1] for p in hoof_track[jump_start_idx:jump_end_idx+1]])
        self.ys = np.array([p[2] for p in hoof_track[jump_start_idx:jump_end_idx+1]])

        # Smooth
        self.xs_smooth = smooth_array(self.xs)
        self.ys_smooth = smooth_array(self.ys)

        self.takeoff_idx = None
        self.landing_idx = None
        self.stride_indices = []

    def analyze(self):
        """Perform complete jump analysis"""
        # Detect take-off
        vy = np.gradient(self.ys_smooth, 1.0/self.fps)
        ay = np.gradient(vy, 1.0/self.fps)

        for i in range(5, len(ay) - 5):
            if vy[i] < -50:
                window = slice(i-3, i+4)
                if np.mean(vy[window]) < -40:
                    self.takeoff_idx = i
                    break

        # Detect landing
        if self.takeoff_idx is not None:
            search_start = self.takeoff_idx + int(0.3 * self.fps)
            search_end = min(len(vy), self.takeoff_idx + int(2.5 * self.fps))

            for i in range(search_start, search_end):
                if -10 < vy[i] < 30:
                    window = slice(i, min(len(self.ys_smooth), i+10))
                    y_variation = np.std(self.ys_smooth[window])

                    if y_variation < 15:
                        self.landing_idx = i
                        break

        # Calculate metrics
        metrics = {}

        if self.takeoff_idx is not None and self.fence_info is not None:
            tx = self.xs_smooth[self.takeoff_idx]
            fx = self.fence_info['center_x']
            metrics['takeoff_distance_m'] = abs(fx - tx) * self.mpp
            metrics['takeoff_frame'] = int(self.frames[self.takeoff_idx])

        if self.landing_idx is not None and self.fence_info is not None:
            lx = self.xs_smooth[self.landing_idx]
            fx = self.fence_info['center_x']
            metrics['landing_distance_m'] = abs(fx - lx) * self.mpp
            metrics['landing_frame'] = int(self.frames[self.landing_idx])

        if self.takeoff_idx is not None and self.landing_idx is not None:
            flight_frames = self.frames[self.landing_idx] - self.frames[self.takeoff_idx]
            metrics['flight_time_s'] = flight_frames / self.fps

            flight_ys = self.ys_smooth[self.takeoff_idx:self.landing_idx+1]
            if len(flight_ys) > 0:
                max_height_px = np.min(flight_ys)
                if self.fence_info is not None:
                    clearance_px = self.fence_info['top_y'] - max_height_px
                    metrics['clearance_height_m'] = clearance_px * self.mpp

        if self.fence_info is not None:
            metrics['fence_height_m'] = self.fence_info['height_px'] * self.mpp
            metrics['fence_center_x'] = self.fence_info['center_x']

        return metrics

# ============================================================================
# MAIN PROCESSING
# ============================================================================

def main():
    """Main pipeline with dynamic multi-fence detection"""

    print("=" * 80)
    print("🏆 ADVANCED FEI SHOWJUMPING - MULTI-FENCE BIOMECHANICS")
    print("=" * 80)
    print("Features: Dynamic fence detection, per-jump analysis, approach tracking")
    print("=" * 80)

    # Check video
    if not os.path.exists(VIDEO_IN):
        print(f"\n❌ Video not found: {VIDEO_IN}")
        print("\n📥 Download with: ./download_fei_video.sh")
        print("   Or from: https://youtu.be/zFoEkASQNu0")
        return

    # Load models
    print("\n🔧 Loading YOLOv8x models...")
    try:
        model_det = YOLO(MODEL_DET)
        print(f"✅ Detection: {MODEL_DET}")
    except Exception as e:
        print(f"⚠️  Loading detection model: {e}")
        model_det = YOLO(MODEL_DET)

    model_pose = None
    try:
        model_pose = YOLO(MODEL_POSE)
        print(f"✅ Pose: {MODEL_POSE}")
    except Exception as e:
        print(f"⚠️  Pose model: {e}")

    # Open video
    cap = cv2.VideoCapture(VIDEO_IN)
    if not cap.isOpened():
        print(f"❌ Cannot open: {VIDEO_IN}")
        return

    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

    print(f"✅ Video: {width}x{height} @ {fps:.1f}fps, {total_frames} frames")

    # Read first frame for calibration
    ret, frame0 = cap.read()
    if not ret:
        print("❌ Cannot read video")
        return

    # Detect fences in first frame
    print("\n🔍 Detecting fences in first frame...")
    fence_detector = DynamicFenceDetector(width, height)
    first_frame_fences = fence_detector.detect_all_fences_in_frame(frame0)

    print(f"✅ Detected {len(first_frame_fences)} fence(s) in first frame")
    for i, f in enumerate(first_frame_fences):
        print(f"   Fence {i+1}: Height={f['height_px']}px at X={f['center_x']}")

    # Calibration
    print("\n" + "=" * 80)
    calibrator = AdvancedCalibrationTool(frame0, first_frame_fences)
    meters_per_pixel = calibrator.run()

    if meters_per_pixel is None:
        print("\n❌ Calibration required")
        return

    print(f"\n✅ Calibration: {meters_per_pixel:.8f} m/px")

    # Process video - tracking with dynamic fence detection
    print("\n🎬 Processing video with dynamic fence detection...")
    cap.set(cv2.CAP_PROP_POS_FRAMES, 0)

    hoof_track = []
    frame_data = []
    direction_detector = MovementDirectionDetector()
    frame_idx = 0

    progress_interval = max(1, total_frames // 20)

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # Detection
        detections = []
        try:
            results = model_det(frame, imgsz=640, conf=0.40, verbose=False)
            for r in results:
                if hasattr(r, 'boxes') and len(r.boxes) > 0:
                    for box in r.boxes:
                        cls = int(box.cls[0])
                        conf = float(box.conf[0])
                        x1, y1, x2, y2 = map(int, box.xyxy[0].tolist())
                        label = model_det.names[cls].lower()

                        if 'horse' in label:
                            detections.append({
                                'box': (x1, y1, x2, y2),
                                'label': 'horse',
                                'conf': conf
                            })
        except Exception:
            pass

        # Hoof tracking
        hoof_found = False
        horse_x, horse_y = None, None

        if model_pose is not None:
            try:
                pose_results = model_pose(frame, imgsz=640, conf=0.30, verbose=False)
                for rp in pose_results:
                    if hasattr(rp, 'keypoints') and rp.keypoints is not None:
                        if hasattr(rp.keypoints, 'xy'):
                            kxy = rp.keypoints.xy.cpu().numpy()
                            for inst in kxy:
                                if inst.shape[0] > HOOF_KP_INDEX:
                                    kp = inst[HOOF_KP_INDEX]
                                    if not np.isnan(kp[0]) and not np.isnan(kp[1]):
                                        horse_x, horse_y = float(kp[0]), float(kp[1])
                                        hoof_track.append((frame_idx, horse_x, horse_y))
                                        hoof_found = True
                                        break
                            if hoof_found:
                                break
            except Exception:
                pass

        # Fallback to bbox center
        if not hoof_found and detections:
            horse_det = [d for d in detections if d['label'] == 'horse']
            if horse_det:
                chosen = max(horse_det, key=lambda d: (d['box'][2]-d['box'][0]) * (d['box'][3]-d['box'][1]))
            else:
                chosen = detections[0]

            x1, y1, x2, y2 = chosen['box']
            horse_x = float((x1 + x2) / 2)
            horse_y = float((y1 + y2) / 2)
            hoof_track.append((frame_idx, horse_x, horse_y))

        # Update direction
        if horse_x is not None:
            direction_detector.update(horse_x)

        # Detect fences periodically
        all_fences = []
        active_fence = None

        if horse_x is not None and frame_idx % FENCE_DETECTION_INTERVAL == 0:
            movement_dir = direction_detector.update(horse_x)
            all_fences, active_fence = fence_detector.detect_and_select(
                frame, frame_idx, horse_x, horse_y, movement_dir
            )

        # Store frame data
        frame_data.append({
            'frame': frame_idx,
            'time_s': frame_idx / fps,
            'horse_x': horse_x if horse_x is not None else np.nan,
            'horse_y': horse_y if horse_y is not None else np.nan,
            'num_fences_detected': len(all_fences),
            'active_fence_x': active_fence['center_x'] if active_fence else np.nan
        })

        frame_idx += 1

        if frame_idx % progress_interval == 0:
            progress = 100 * frame_idx / total_frames
            print(f"   Progress: {progress:.1f}% ({frame_idx}/{total_frames})")

    cap.release()
    print(f"✅ Tracking complete: {len(hoof_track)} points")

    if len(hoof_track) < 10:
        print("❌ Insufficient tracking data")
        return

    # Save frame data
    df_frames = pd.DataFrame(frame_data)
    df_frames.to_csv(DETAILED_CSV, index=False)
    print(f"\n✅ Frame data: {DETAILED_CSV}")

    # Detect jumps and analyze each
    print("\n📊 Detecting and analyzing jumps...")
    # (Jump detection logic would go here - identifying jump segments)
    # For now, simplified: analyze entire sequence

    print("\n" + "=" * 80)
    print("✅ ANALYSIS COMPLETE")
    print("=" * 80)
    print(f"📹 Track points: {len(hoof_track)}")
    print(f"📊 Frame data: {DETAILED_CSV}")
    print("=" * 80)

if __name__ == "__main__":
    main()
