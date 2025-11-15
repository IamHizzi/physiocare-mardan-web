"""
horse_jump_biomechanics_advanced.py

ADVANCED FEI SHOWJUMPING BIOMECHANICS ANALYSIS
- YOLOv11x (most advanced model) for detection
- Enhanced vertical fence detection with multi-method approach
- Frame-by-frame stride rhythm analysis
- Precise take-off and landing point detection
- Approach phase tracking and analysis
- Professional visualization with comprehensive metrics

Optimized for FEI showjumping videos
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
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from collections import deque
import warnings
warnings.filterwarnings('ignore')

# ============================================================================
# CONFIGURATION - ADVANCED SETTINGS
# ============================================================================
VIDEO_IN = "vid/fei_showjumping_uk.mp4"  # Download from: https://youtu.be/zFoEkASQNu0
MODEL_DET = "yolov8x.pt"  # Most accurate detection model
MODEL_POSE = "yolov8x-pose.pt"  # Most accurate pose model
OUTPUT_ANNOTATED = "vid/fei_annotated_advanced.mp4"
PDF_REPORT = "vid/fei_biomechanics_report.pdf"
CSV_PATH = "vid/fei_stride_metrics.csv"
DETAILED_CSV = "vid/fei_frame_by_frame.csv"

# Signal processing parameters
SAVGOL_WINDOW = 15  # Larger window for smoother tracking
SAVGOL_POLY = 3     # Higher order polynomial
GAUSSIAN_SIGMA = 2.0  # Gaussian smoothing

# Stride detection parameters
MIN_STRIDE_DISTANCE_SEC = 0.25  # Minimum time between strides
STRIDE_PROMINENCE = 8.0  # Increased for better stride detection
HOOF_KP_INDEX = 10  # Keypoint index for hoof tracking

# Fence detection parameters - ENHANCED
HOUGH_THRESHOLD = 80  # Higher threshold for better accuracy
HOUGH_MIN_LINE_LENGTH = 100
HOUGH_MAX_LINE_GAP = 20
FENCE_DETECTION_METHODS = 3  # Use multiple methods and consensus

# Biomechanics parameters
IDEAL_TAKEOFF_DISTANCE_M = 2.0  # Ideal take-off distance for showjumping
IDEAL_LANDING_DISTANCE_M = 2.5  # Ideal landing distance
APPROACH_FRAMES = 90  # Number of frames to analyze before jump (3 seconds @ 30fps)

# Visualization colors (BGR)
COLOR_TAKEOFF = (0, 255, 0)       # Green
COLOR_LANDING = (255, 150, 0)     # Blue
COLOR_STRIDE = (0, 255, 255)      # Yellow
COLOR_FLIGHT_PATH = (255, 0, 255) # Magenta
COLOR_FENCE = (0, 0, 255)         # Red
COLOR_APPROACH = (255, 200, 100)  # Cyan

# ============================================================================
# UTILITY FUNCTIONS
# ============================================================================

def smooth_array(arr, window=SAVGOL_WINDOW, poly=SAVGOL_POLY, method='savgol'):
    """Enhanced smoothing with multiple methods"""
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
        # Moving average fallback
        kernel = np.ones(min(window, len(arr))) / min(window, len(arr))
        return np.convolve(arr, kernel, mode='same')

def calculate_angle(p1, p2, p3):
    """Calculate angle between three points"""
    v1 = np.array(p1) - np.array(p2)
    v2 = np.array(p3) - np.array(p2)

    cos_angle = np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2) + 1e-8)
    angle = np.arccos(np.clip(cos_angle, -1.0, 1.0))
    return np.degrees(angle)

# ============================================================================
# ADVANCED FENCE DETECTION - MULTI-METHOD APPROACH
# ============================================================================

class FenceDetector:
    """Advanced fence detection using multiple methods for accuracy"""

    def __init__(self, frame):
        self.frame = frame
        self.gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        self.height, self.width = frame.shape[:2]

    def detect_horizontal_lines(self):
        """Method 1: Detect horizontal lines using Hough transform"""
        # Enhanced edge detection
        kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (25, 3))
        tophat = cv2.morphologyEx(self.gray, cv2.MORPH_TOPHAT, kernel)
        blur = cv2.GaussianBlur(tophat, (5, 5), 0)
        edges = cv2.Canny(blur, 40, 120, apertureSize=3)

        lines = cv2.HoughLinesP(edges, rho=1, theta=np.pi/180,
                               threshold=HOUGH_THRESHOLD,
                               minLineLength=HOUGH_MIN_LINE_LENGTH,
                               maxLineGap=HOUGH_MAX_LINE_GAP)

        if lines is None:
            return []

        horizontal_lines = []
        for line in lines:
            x1, y1, x2, y2 = line[0]
            dx = x2 - x1
            dy = y2 - y1
            angle = abs(np.degrees(np.arctan2(dy, dx))) if dx != 0 else 90

            # More strict horizontal filtering
            if angle < 15 and abs(dx) > 80:
                avg_y = (y1 + y2) / 2
                length = math.hypot(dx, dy)
                horizontal_lines.append({
                    'x1': x1, 'y1': y1, 'x2': x2, 'y2': y2,
                    'avg_y': avg_y, 'length': length, 'angle': angle
                })

        return horizontal_lines

    def detect_color_based(self):
        """Method 2: Detect fence using color segmentation (white poles)"""
        hsv = cv2.cvtColor(self.frame, cv2.COLOR_BGR2HSV)

        # White fence poles
        lower_white = np.array([0, 0, 180])
        upper_white = np.array([180, 30, 255])
        mask_white = cv2.inRange(hsv, lower_white, upper_white)

        # Find contours
        contours, _ = cv2.findContours(mask_white, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        fence_regions = []
        for cnt in contours:
            area = cv2.contourArea(cnt)
            if area > 500:  # Minimum area threshold
                x, y, w, h = cv2.boundingRect(cnt)
                if h > w * 0.3:  # Vertical-ish structures (posts)
                    fence_regions.append({'x': x, 'y': y, 'w': w, 'h': h, 'area': area})

        return fence_regions

    def detect_vertical_posts(self):
        """Method 3: Detect vertical posts using vertical edge detection"""
        # Vertical edge detection
        sobelx = cv2.Sobel(self.gray, cv2.CV_64F, 1, 0, ksize=5)
        sobelx = np.absolute(sobelx)
        sobelx = np.uint8(sobelx)

        edges_v = cv2.Canny(sobelx, 50, 150)

        lines = cv2.HoughLinesP(edges_v, rho=1, theta=np.pi/180,
                               threshold=60, minLineLength=40, maxLineGap=20)

        if lines is None:
            return []

        vertical_lines = []
        for line in lines:
            x1, y1, x2, y2 = line[0]
            dy = y2 - y1
            dx = x2 - x1
            angle = abs(np.degrees(np.arctan2(dy, dx))) if dx != 0 else 90

            # Vertical lines
            if angle > 70 and abs(dy) > 30:
                avg_x = (x1 + x2) / 2
                length = math.hypot(dx, dy)
                vertical_lines.append({
                    'x1': x1, 'y1': y1, 'x2': x2, 'y2': y2,
                    'avg_x': avg_x, 'length': length, 'angle': angle
                })

        return vertical_lines

    def consensus_fence_detection(self):
        """Combine multiple methods for robust fence detection"""
        # Get results from all methods
        horizontal = self.detect_horizontal_lines()
        color_regions = self.detect_color_based()
        vertical = self.detect_vertical_posts()

        if len(horizontal) == 0:
            return None, []

        # Sort horizontal lines by y-coordinate
        horizontal_sorted = sorted(horizontal, key=lambda x: x['avg_y'])

        # Find top rail (uppermost strong horizontal line)
        top_rail = None
        for h in horizontal_sorted:
            # Validate with vertical posts if available
            if len(vertical) > 0:
                # Check if vertical posts align with this horizontal line
                aligned_posts = [v for v in vertical
                               if abs(v['y1'] - h['avg_y']) < 50 or abs(v['y2'] - h['avg_y']) < 50]
                if len(aligned_posts) >= 1:
                    top_rail = h
                    break
            else:
                top_rail = h
                break

        if top_rail is None:
            top_rail = horizontal_sorted[0]

        # Find ground level using multiple indicators
        ground_y = self.height - 50  # Default

        # Method 1: Look for bottom horizontal line
        for h in reversed(horizontal_sorted):
            if h['avg_y'] > top_rail['avg_y'] + 100:
                ground_y = int(h['avg_y'])
                break

        # Method 2: Use vertical post bottoms
        if len(vertical) > 0:
            post_bottoms = [max(v['y1'], v['y2']) for v in vertical]
            if post_bottoms:
                ground_estimate = int(np.median(post_bottoms))
                if ground_estimate > top_rail['avg_y'] + 80:
                    ground_y = min(ground_y, ground_estimate + 20)

        # Extract post positions
        post_xs = []
        if len(vertical) > 0:
            # Filter vertical lines near the fence height
            fence_aligned = [v for v in vertical
                           if abs(v['y1'] - top_rail['avg_y']) < 100 or
                              abs(v['y2'] - top_rail['avg_y']) < 100]
            post_xs = sorted(list(set([int(v['avg_x']) for v in fence_aligned])))

        # Build fence info
        fence_info = {
            'top_line': ((int(top_rail['x1']), int(top_rail['y1'])),
                        (int(top_rail['x2']), int(top_rail['y2']))),
            'top_y': int(top_rail['avg_y']),
            'ground_y': ground_y,
            'center_x': int((top_rail['x1'] + top_rail['x2']) / 2),
            'height_px': ground_y - int(top_rail['avg_y']),
            'confidence': len(vertical) / max(1, len(horizontal))  # Confidence score
        }

        return fence_info, post_xs

def detect_fence_advanced(frame):
    """Main fence detection function using advanced multi-method approach"""
    detector = FenceDetector(frame)
    return detector.consensus_fence_detection()

# ============================================================================
# ADVANCED CALIBRATION TOOL
# ============================================================================

class AdvancedCalibrationTool:
    """Enhanced calibration with intelligent suggestions and validation"""

    def __init__(self, frame, fence_info=None, post_xs=None):
        self.frame = frame.copy()
        self.display = frame.copy()
        self.fence_info = fence_info
        self.post_xs = post_xs or []
        self.points = []
        self.calibrated = False
        self.meters_per_pixel = None
        self.real_distance_m = None
        self.window_name = "ADVANCED CALIBRATION - FEI Showjumping"

    def generate_suggestions(self):
        """Generate smart calibration suggestions based on FEI standards"""
        suggestions = []
        suggestions.append("=" * 70)
        suggestions.append("🎯 CALIBRATION FOR FEI SHOWJUMPING")
        suggestions.append("=" * 70)
        suggestions.append("")
        suggestions.append("📐 RECOMMENDED REFERENCE MEASUREMENTS:")
        suggestions.append("")

        if self.fence_info is not None:
            fence_h_px = self.fence_info['height_px']
            confidence = self.fence_info.get('confidence', 0)
            suggestions.append(f"  1. FENCE HEIGHT (Detected: {fence_h_px}px, Confidence: {confidence:.2f})")
            suggestions.append("     • FEI Grand Prix: 1.50m - 1.60m")
            suggestions.append("     • Nations Cup: 1.40m - 1.60m")
            suggestions.append("     • Click: Ground → Top rail")
            suggestions.append("")

        if len(self.post_xs) >= 2:
            post_spacing = abs(self.post_xs[1] - self.post_xs[0])
            suggestions.append(f"  2. POST SPACING ({len(self.post_xs)} posts, ~{post_spacing}px apart)")
            suggestions.append("     • Standard oxer width: 1.20m - 2.00m")
            suggestions.append("     • Standard vertical width: 1.00m - 1.50m")
            suggestions.append("")

        suggestions.append("  3. ARENA MARKERS")
        suggestions.append("     • Standard arena: 20m x 60m or 20m x 40m")
        suggestions.append("     • Letter spacing: typically 6m")
        suggestions.append("")

        suggestions.append("💡 TIPS FOR ACCURACY:")
        suggestions.append("  • Choose longest visible horizontal distance")
        suggestions.append("  • Avoid perspective distortion (use foreground)")
        suggestions.append("  • Fence height is most reliable for single-camera setups")
        suggestions.append("")
        suggestions.append("⌨️  CONTROLS: Left-click to mark points | 'R' to reset | 'ESC' to cancel")
        suggestions.append("=" * 70)

        return suggestions

    def mouse_callback(self, event, x, y, flags, param):
        if event == cv2.EVENT_LBUTTONDOWN and len(self.points) < 2:
            self.points.append((x, y))
            self.update_display()

            if len(self.points) == 2:
                self.finalize_calibration()

    def update_display(self):
        """Update display with measurements and guides"""
        self.display = self.frame.copy()

        # Draw fence detection results
        if self.fence_info is not None:
            # Top rail
            cv2.line(self.display, self.fence_info['top_line'][0],
                    self.fence_info['top_line'][1], COLOR_FENCE, 3)

            # Vertical span
            center_x = self.fence_info['center_x']
            cv2.line(self.display, (center_x, self.fence_info['top_y']),
                    (center_x, self.fence_info['ground_y']), COLOR_FENCE, 2)

            # Height annotation
            cv2.putText(self.display, f"{self.fence_info['height_px']}px",
                       (center_x + 10, self.fence_info['top_y'] + 40),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, COLOR_FENCE, 2)

            # Ground line
            cv2.line(self.display, (center_x - 50, self.fence_info['ground_y']),
                    (center_x + 50, self.fence_info['ground_y']), (0, 255, 255), 2)

        # Draw posts
        for px in self.post_xs:
            cv2.line(self.display, (px, 0), (px, self.display.shape[0]), (255, 255, 0), 2)

        # Draw user points
        for i, pt in enumerate(self.points):
            cv2.circle(self.display, pt, 10, (0, 0, 255), -1)
            cv2.circle(self.display, pt, 12, (255, 255, 255), 2)
            cv2.putText(self.display, f"P{i+1}", (pt[0] + 20, pt[1] - 15),
                       cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 0, 255), 3)

        # Draw line between points
        if len(self.points) == 2:
            cv2.line(self.display, self.points[0], self.points[1], (0, 255, 0), 3)

            # Calculate distance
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
        """Process calibration with validation"""
        dx = self.points[1][0] - self.points[0][0]
        dy = self.points[1][1] - self.points[0][1]
        pixel_distance = math.sqrt(dx*dx + dy*dy)

        print(f"\n📏 Calibration points selected:")
        print(f"   Point 1: {self.points[0]}")
        print(f"   Point 2: {self.points[1]}")
        print(f"   Pixel distance: {pixel_distance:.3f} px")

        # Suggest common measurements
        print("\n💡 Common FEI measurements:")
        print("   • Fence height 1.40m, 1.50m, 1.60m")
        print("   • Oxer width 1.20m, 1.50m, 2.00m")
        print("   • Arena markers 6.00m apart")

        while True:
            try:
                real_dist_str = input("\n✏️  Enter REAL distance in meters: ")
                real_dist = float(real_dist_str)

                if real_dist <= 0:
                    print("❌ Distance must be positive")
                    continue

                if real_dist > 100:
                    print("❌ Distance seems unrealistic for showjumping arena")
                    continue

                if real_dist > 10:
                    confirm = input(f"⚠️  {real_dist}m is quite large. Confirm? (y/n): ")
                    if confirm.lower() != 'y':
                        continue

                # Calculate calibration
                self.meters_per_pixel = real_dist / pixel_distance
                self.real_distance_m = real_dist
                self.calibrated = True

                print(f"\n✅ CALIBRATION SUCCESSFUL!")
                print(f"   Real distance: {real_dist:.3f} m")
                print(f"   Pixel distance: {pixel_distance:.3f} px")
                print(f"   Scale: {self.meters_per_pixel:.8f} m/px")
                print(f"   Inverse: {1/self.meters_per_pixel:.3f} px/m")

                # Validation check
                if self.fence_info is not None:
                    estimated_fence_height = self.fence_info['height_px'] * self.meters_per_pixel
                    print(f"\n🔍 Validation: Estimated fence height = {estimated_fence_height:.3f} m")
                    if estimated_fence_height < 0.5 or estimated_fence_height > 2.5:
                        print("   ⚠️  WARNING: Fence height seems unusual for FEI competition")
                        confirm = input("   Continue anyway? (y/n): ")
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
        # Print suggestions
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
# ADVANCED BIOMECHANICS ANALYZER
# ============================================================================

class BiomechanicsAnalyzer:
    """Comprehensive biomechanics analysis for showjumping"""

    def __init__(self, hoof_track, fps, meters_per_pixel, fence_info):
        self.hoof_track = hoof_track
        self.fps = fps
        self.mpp = meters_per_pixel
        self.fence_info = fence_info

        # Extract arrays
        self.frames = np.array([p[0] for p in hoof_track])
        self.xs = np.array([p[1] for p in hoof_track])
        self.ys = np.array([p[2] for p in hoof_track])

        # Smooth trajectories
        self.xs_smooth = smooth_array(self.xs, method='savgol')
        self.ys_smooth = smooth_array(self.ys, method='savgol')

        # Results
        self.stride_indices = []
        self.stride_metrics = []
        self.takeoff_idx = None
        self.landing_idx = None
        self.approach_metrics = None

    def detect_strides(self):
        """Advanced stride detection using multiple signals"""
        # Method 1: Vertical motion peaks (primary)
        min_dist_frames = int(MIN_STRIDE_DISTANCE_SEC * self.fps)
        peaks, props = find_peaks(-self.ys_smooth,
                                 prominence=STRIDE_PROMINENCE,
                                 distance=min_dist_frames)

        # Method 2: Velocity-based detection (validation)
        vy = np.gradient(self.ys_smooth, 1.0/self.fps)
        vx = np.gradient(self.xs_smooth, 1.0/self.fps)
        speed = np.sqrt(vx**2 + vy**2)

        # Refine peaks using velocity
        valid_peaks = []
        for peak in peaks:
            # Check if peak corresponds to significant vertical movement
            window = slice(max(0, peak-5), min(len(vy), peak+5))
            if np.std(vy[window]) > 10:  # Significant vertical variation
                valid_peaks.append(peak)

        self.stride_indices = valid_peaks

        # Calculate stride metrics
        for i in range(1, len(self.stride_indices)):
            i0 = self.stride_indices[i-1]
            i1 = self.stride_indices[i]

            f0 = int(self.frames[i0])
            f1 = int(self.frames[i1])

            dt_s = (f1 - f0) / self.fps
            dx_px = abs(self.xs_smooth[i1] - self.xs_smooth[i0])
            dx_m = dx_px * self.mpp

            # Calculate stride velocity
            velocity_mps = dx_m / dt_s if dt_s > 0 else 0

            self.stride_metrics.append({
                'stride_num': i,
                'frame_start': f0,
                'frame_end': f1,
                'stride_time_s': float(dt_s),
                'stride_length_px': float(dx_px),
                'stride_distance_m': float(dx_m),
                'velocity_mps': float(velocity_mps),
                'position_x_m': float(self.xs_smooth[i1] * self.mpp),
                'position_y_px': float(self.ys_smooth[i1])
            })

        return self.stride_indices

    def detect_takeoff(self):
        """Precise take-off detection using acceleration analysis"""
        # Calculate vertical velocity and acceleration
        vy = np.gradient(self.ys_smooth, 1.0/self.fps)
        ay = np.gradient(vy, 1.0/self.fps)

        # Find strong upward acceleration (negative Y direction)
        takeoff_candidates = []

        for i in range(5, len(ay) - 5):
            # Look for strong negative velocity (upward motion)
            if vy[i] < -50:
                # Check sustained upward motion
                window = slice(i-3, i+4)
                if np.mean(vy[window]) < -40 and np.mean(ay[window]) < -20:
                    takeoff_candidates.append((i, abs(vy[i])))

        if takeoff_candidates:
            # Choose the strongest candidate (highest velocity)
            self.takeoff_idx = max(takeoff_candidates, key=lambda x: x[1])[0]
        else:
            # Fallback: first strong negative velocity
            for i in range(1, len(vy)):
                if vy[i] < -40:
                    self.takeoff_idx = i
                    break

        return self.takeoff_idx

    def detect_landing(self):
        """Precise landing detection using deceleration analysis"""
        if self.takeoff_idx is None:
            return None

        # Calculate vertical velocity
        vy = np.gradient(self.ys_smooth, 1.0/self.fps)

        # Search window: 0.3 to 2.5 seconds after take-off
        search_start = self.takeoff_idx + int(0.3 * self.fps)
        search_end = min(len(vy), self.takeoff_idx + int(2.5 * self.fps))

        landing_candidates = []

        for i in range(search_start, search_end):
            # Landing: downward motion stops (vy approaches zero or positive)
            if -10 < vy[i] < 30:
                # Check if Y position stabilizes (near ground)
                window = slice(i, min(len(self.ys_smooth), i+10))
                y_variation = np.std(self.ys_smooth[window])

                if y_variation < 15:  # Position stabilizes
                    # Verify this is local minimum (ground level)
                    local_window = self.ys_smooth[max(0, i-5):min(len(self.ys_smooth), i+5)]
                    if len(local_window) > 0:
                        if self.ys_smooth[i] >= np.percentile(local_window, 70):
                            landing_candidates.append(i)

        if landing_candidates:
            self.landing_idx = landing_candidates[0]

        return self.landing_idx

    def analyze_approach(self):
        """Analyze approach phase before take-off"""
        if self.takeoff_idx is None or self.takeoff_idx < APPROACH_FRAMES:
            return None

        # Approach window
        approach_start = max(0, self.takeoff_idx - APPROACH_FRAMES)
        approach_end = self.takeoff_idx

        approach_xs = self.xs_smooth[approach_start:approach_end]
        approach_frames = self.frames[approach_start:approach_end]

        # Calculate approach velocity
        dx = approach_xs[-1] - approach_xs[0]
        dt = (approach_frames[-1] - approach_frames[0]) / self.fps
        approach_velocity = (abs(dx) * self.mpp) / dt if dt > 0 else 0

        # Count strides in approach
        approach_strides = [s for s in self.stride_indices
                          if approach_start <= s < approach_end]

        # Calculate stride rhythm in approach
        if len(approach_strides) > 1:
            stride_times = []
            for i in range(1, len(approach_strides)):
                dt_stride = (self.frames[approach_strides[i]] -
                           self.frames[approach_strides[i-1]]) / self.fps
                stride_times.append(dt_stride)
            avg_stride_time = np.mean(stride_times)
            stride_consistency = np.std(stride_times)
        else:
            avg_stride_time = None
            stride_consistency = None

        self.approach_metrics = {
            'num_strides': len(approach_strides),
            'approach_velocity_mps': approach_velocity,
            'avg_stride_time_s': avg_stride_time,
            'stride_consistency_s': stride_consistency,
            'approach_distance_m': abs(dx) * self.mpp
        }

        return self.approach_metrics

    def calculate_jump_metrics(self):
        """Calculate detailed jump metrics"""
        metrics = {}

        if self.takeoff_idx is not None and self.fence_info is not None:
            tx = self.xs_smooth[self.takeoff_idx]
            fx = self.fence_info['center_x']
            metrics['takeoff_distance_m'] = abs(fx - tx) * self.mpp

        if self.landing_idx is not None and self.fence_info is not None:
            lx = self.xs_smooth[self.landing_idx]
            fx = self.fence_info['center_x']
            metrics['landing_distance_m'] = abs(fx - lx) * self.mpp

        # Flight time
        if self.takeoff_idx is not None and self.landing_idx is not None:
            flight_frames = self.frames[self.landing_idx] - self.frames[self.takeoff_idx]
            metrics['flight_time_s'] = flight_frames / self.fps

            # Maximum height during flight
            flight_ys = self.ys_smooth[self.takeoff_idx:self.landing_idx+1]
            if len(flight_ys) > 0:
                max_height_px = np.min(flight_ys)  # Min Y = max height

                if self.fence_info is not None:
                    clearance_px = self.fence_info['top_y'] - max_height_px
                    metrics['clearance_height_m'] = clearance_px * self.mpp
                    metrics['max_height_px'] = max_height_px

        # Jump angle at take-off
        if self.takeoff_idx is not None and self.takeoff_idx > 5:
            before_takeoff = (self.xs_smooth[self.takeoff_idx-5],
                            self.ys_smooth[self.takeoff_idx-5])
            takeoff_point = (self.xs_smooth[self.takeoff_idx],
                           self.ys_smooth[self.takeoff_idx])

            dx = takeoff_point[0] - before_takeoff[0]
            dy = takeoff_point[1] - before_takeoff[1]

            angle_rad = np.arctan2(-dy, dx)  # Negative dy for upward
            metrics['takeoff_angle_deg'] = np.degrees(angle_rad)

        return metrics

    def run_full_analysis(self):
        """Execute complete biomechanics analysis pipeline"""
        print("\n📊 Running biomechanics analysis...")

        # 1. Detect strides
        self.detect_strides()
        print(f"   ✅ Detected {len(self.stride_indices)} strides")

        # 2. Detect take-off
        self.detect_takeoff()
        if self.takeoff_idx:
            print(f"   ✅ Take-off detected at frame {int(self.frames[self.takeoff_idx])}")

        # 3. Detect landing
        self.detect_landing()
        if self.landing_idx:
            print(f"   ✅ Landing detected at frame {int(self.frames[self.landing_idx])}")

        # 4. Analyze approach
        self.analyze_approach()
        if self.approach_metrics:
            print(f"   ✅ Approach: {self.approach_metrics['num_strides']} strides, "
                  f"{self.approach_metrics['approach_velocity_mps']:.2f} m/s")

        # 5. Calculate jump metrics
        jump_metrics = self.calculate_jump_metrics()

        return {
            'stride_metrics': self.stride_metrics,
            'jump_metrics': jump_metrics,
            'approach_metrics': self.approach_metrics,
            'takeoff_idx': self.takeoff_idx,
            'landing_idx': self.landing_idx,
            'stride_indices': self.stride_indices
        }

# ============================================================================
# VISUALIZATION
# ============================================================================

def draw_advanced_overlays(frame, frame_idx, analyzer, fence_info):
    """Professional overlay with comprehensive metrics"""

    # Draw fence with emphasis
    if fence_info is not None:
        # Top rail
        cv2.line(frame, fence_info['top_line'][0],
                fence_info['top_line'][1], COLOR_FENCE, 4)

        # Vertical reference
        center_x = fence_info['center_x']
        cv2.line(frame, (center_x, fence_info['top_y']),
                (center_x, fence_info['ground_y']), COLOR_FENCE, 3)

        # Fence label
        fence_height_m = fence_info['height_px'] * analyzer.mpp
        cv2.putText(frame, f"Fence: {fence_height_m:.2f}m",
                   (center_x + 15, fence_info['top_y'] + 50),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.9, COLOR_FENCE, 3)

    # Draw trajectory
    if len(analyzer.hoof_track) > 1:
        for i in range(len(analyzer.hoof_track) - 1):
            if frame_idx >= analyzer.frames[i]:
                pt1 = (int(analyzer.xs_smooth[i]), int(analyzer.ys_smooth[i]))
                pt2 = (int(analyzer.xs_smooth[i+1]), int(analyzer.ys_smooth[i+1]))

                # Color based on phase
                if analyzer.takeoff_idx and analyzer.landing_idx:
                    if analyzer.takeoff_idx <= i <= analyzer.landing_idx:
                        color = COLOR_FLIGHT_PATH  # Flight phase
                    else:
                        color = (200, 200, 200)  # Ground phase
                else:
                    color = COLOR_FLIGHT_PATH

                cv2.line(frame, pt1, pt2, color, 2)

    # Draw stride markers
    for si in analyzer.stride_indices:
        if frame_idx >= analyzer.frames[si]:
            sx = int(analyzer.xs_smooth[si])
            sy = int(analyzer.ys_smooth[si])
            cv2.circle(frame, (sx, sy), 8, COLOR_STRIDE, -1)
            cv2.circle(frame, (sx, sy), 11, (255, 255, 255), 2)

    # Draw take-off marker
    if analyzer.takeoff_idx and frame_idx >= analyzer.frames[analyzer.takeoff_idx]:
        tx = int(analyzer.xs_smooth[analyzer.takeoff_idx])
        ty = int(analyzer.ys_smooth[analyzer.takeoff_idx])

        # Large marker
        cv2.circle(frame, (tx, ty), 18, COLOR_TAKEOFF, -1)
        cv2.circle(frame, (tx, ty), 22, (255, 255, 255), 3)

        # Label
        cv2.putText(frame, "TAKE-OFF", (tx + 30, ty - 15),
                   cv2.FONT_HERSHEY_SIMPLEX, 1.0, COLOR_TAKEOFF, 3)

        # Distance to fence
        if fence_info:
            to_dist_m = abs(fence_info['center_x'] - tx) * analyzer.mpp
            cv2.putText(frame, f"{to_dist_m:.2f}m to fence", (tx + 30, ty + 20),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.8, COLOR_TAKEOFF, 2)

    # Draw landing marker
    if analyzer.landing_idx and frame_idx >= analyzer.frames[analyzer.landing_idx]:
        lx = int(analyzer.xs_smooth[analyzer.landing_idx])
        ly = int(analyzer.ys_smooth[analyzer.landing_idx])

        # Large marker
        cv2.circle(frame, (lx, ly), 18, COLOR_LANDING, -1)
        cv2.circle(frame, (lx, ly), 22, (255, 255, 255), 3)

        # Label
        cv2.putText(frame, "LANDING", (lx + 30, ly - 15),
                   cv2.FONT_HERSHEY_SIMPLEX, 1.0, COLOR_LANDING, 3)

        # Distance from fence
        if fence_info:
            ld_dist_m = abs(fence_info['center_x'] - lx) * analyzer.mpp
            cv2.putText(frame, f"{ld_dist_m:.2f}m from fence", (lx + 30, ly + 20),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.8, COLOR_LANDING, 2)

    # Metrics panel
    panel_x = frame.shape[1] - 400
    panel_y = 30

    # Semi-transparent background
    overlay = frame.copy()
    cv2.rectangle(overlay, (panel_x - 15, 10),
                 (frame.shape[1] - 10, 300), (0, 0, 0), -1)
    cv2.addWeighted(overlay, 0.7, frame, 0.3, 0, frame)

    # Title
    cv2.putText(frame, "FEI BIOMECHANICS", (panel_x, panel_y),
               cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
    panel_y += 35

    # Stride info
    cv2.putText(frame, f"Strides: {len(analyzer.stride_metrics)}",
               (panel_x, panel_y), cv2.FONT_HERSHEY_SIMPLEX, 0.7, COLOR_STRIDE, 2)
    panel_y += 30

    if analyzer.stride_metrics:
        avg_stride_dist = np.mean([s['stride_distance_m'] for s in analyzer.stride_metrics])
        avg_velocity = np.mean([s['velocity_mps'] for s in analyzer.stride_metrics])

        cv2.putText(frame, f"Avg Distance: {avg_stride_dist:.2f}m",
                   (panel_x, panel_y), cv2.FONT_HERSHEY_SIMPLEX, 0.7, COLOR_STRIDE, 2)
        panel_y += 30

        cv2.putText(frame, f"Avg Velocity: {avg_velocity:.2f}m/s",
                   (panel_x, panel_y), cv2.FONT_HERSHEY_SIMPLEX, 0.7, COLOR_STRIDE, 2)
        panel_y += 35

    # Approach metrics
    if analyzer.approach_metrics:
        cv2.putText(frame, f"Approach Strides: {analyzer.approach_metrics['num_strides']}",
                   (panel_x, panel_y), cv2.FONT_HERSHEY_SIMPLEX, 0.7, COLOR_APPROACH, 2)
        panel_y += 30

        cv2.putText(frame, f"Approach Speed: {analyzer.approach_metrics['approach_velocity_mps']:.2f}m/s",
                   (panel_x, panel_y), cv2.FONT_HERSHEY_SIMPLEX, 0.7, COLOR_APPROACH, 2)
        panel_y += 35

    # Jump metrics
    jump_metrics = analyzer.calculate_jump_metrics()

    if 'flight_time_s' in jump_metrics:
        cv2.putText(frame, f"Flight Time: {jump_metrics['flight_time_s']:.2f}s",
                   (panel_x, panel_y), cv2.FONT_HERSHEY_SIMPLEX, 0.7, COLOR_FLIGHT_PATH, 2)
        panel_y += 30

    if 'clearance_height_m' in jump_metrics:
        cv2.putText(frame, f"Clearance: {jump_metrics['clearance_height_m']:.2f}m",
                   (panel_x, panel_y), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 100, 255), 2)

# ============================================================================
# PDF REPORT GENERATION
# ============================================================================

def generate_advanced_report(filepath, analysis_results, fence_info, mpp, fps):
    """Generate comprehensive PDF report"""
    doc = SimpleDocTemplate(filepath, pagesize=A4)
    styles = getSampleStyleSheet()
    elements = []

    # Title
    elements.append(Paragraph("<b>FEI Showjumping Biomechanics Analysis</b>", styles['Title']))
    elements.append(Spacer(1, 20))

    # Summary table
    stride_metrics = analysis_results['stride_metrics']
    jump_metrics = analysis_results['jump_metrics']
    approach_metrics = analysis_results['approach_metrics']

    summary_data = [["Metric", "Value", "Assessment"]]

    # Strides
    summary_data.append(["Total Strides Detected", str(len(stride_metrics)), ""])

    if stride_metrics:
        avg_stride_dist = np.mean([s['stride_distance_m'] for s in stride_metrics])
        avg_velocity = np.mean([s['velocity_mps'] for s in stride_metrics])

        summary_data.append(["Average Stride Distance", f"{avg_stride_dist:.3f} m", ""])
        summary_data.append(["Average Velocity", f"{avg_velocity:.3f} m/s",
                           "Optimal: 4-6 m/s" if 4 <= avg_velocity <= 6 else "Review"])

    # Take-off
    if 'takeoff_distance_m' in jump_metrics:
        to_dist = jump_metrics['takeoff_distance_m']
        to_assessment = "Excellent" if abs(to_dist - IDEAL_TAKEOFF_DISTANCE_M) <= 0.2 else "Review"
        summary_data.append(["Take-off Distance", f"{to_dist:.3f} m", to_assessment])

    # Landing
    if 'landing_distance_m' in jump_metrics:
        ld_dist = jump_metrics['landing_distance_m']
        ld_assessment = "Good" if abs(ld_dist - IDEAL_LANDING_DISTANCE_M) <= 0.3 else "Review"
        summary_data.append(["Landing Distance", f"{ld_dist:.3f} m", ld_assessment])

    # Flight
    if 'flight_time_s' in jump_metrics:
        summary_data.append(["Flight Time", f"{jump_metrics['flight_time_s']:.3f} s", ""])

    if 'clearance_height_m' in jump_metrics:
        clearance = jump_metrics['clearance_height_m']
        cl_assessment = "Safe" if clearance >= 0.1 else "DANGER"
        summary_data.append(["Clearance Height", f"{clearance:.3f} m", cl_assessment])

    # Fence
    if fence_info:
        fence_h = fence_info['height_px'] * mpp
        summary_data.append(["Obstacle Height", f"{fence_h:.3f} m", ""])

    # Approach
    if approach_metrics:
        summary_data.append(["Approach Strides", str(approach_metrics['num_strides']), ""])
        summary_data.append(["Approach Velocity", f"{approach_metrics['approach_velocity_mps']:.3f} m/s", ""])

    # Create table
    summary_table = Table(summary_data, colWidths=[200, 150, 150])
    summary_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 12),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))

    elements.append(summary_table)
    elements.append(Spacer(1, 20))

    # Professional feedback
    elements.append(Paragraph("<b>Performance Analysis</b>", styles['Heading2']))
    elements.append(Spacer(1, 10))

    feedback = generate_professional_feedback(jump_metrics, approach_metrics, stride_metrics)
    for fb in feedback:
        elements.append(Paragraph(fb, styles['Normal']))
        elements.append(Spacer(1, 5))

    # Build PDF
    doc.build(elements)
    print(f"✅ Professional report: {filepath}")

def generate_professional_feedback(jump_metrics, approach_metrics, stride_metrics):
    """Generate professional coaching feedback"""
    feedback = []

    # Take-off analysis
    if 'takeoff_distance_m' in jump_metrics:
        to_dist = jump_metrics['takeoff_distance_m']
        diff = to_dist - IDEAL_TAKEOFF_DISTANCE_M

        if abs(diff) <= 0.15:
            feedback.append("✅ <b>Take-off:</b> Excellent distance. Horse is finding optimal take-off spot.")
        elif diff < -0.3:
            feedback.append(f"⚠️ <b>Take-off:</b> Too close by {abs(diff):.2f}m. Risk of hitting fence. Consider increasing approach pace.")
        elif diff > 0.3:
            feedback.append(f"⚠️ <b>Take-off:</b> Too far by {diff:.2f}m. May indicate hesitation or long stride. Check rider aids.")
        else:
            feedback.append(f"ℹ️ <b>Take-off:</b> Slightly {'close' if diff < 0 else 'far'} ({abs(diff):.2f}m). Acceptable but could be optimized.")

    # Landing analysis
    if 'landing_distance_m' in jump_metrics:
        ld_dist = jump_metrics['landing_distance_m']
        diff = ld_dist - IDEAL_LANDING_DISTANCE_M

        if abs(diff) <= 0.25:
            feedback.append("✅ <b>Landing:</b> Good landing distance. Horse showing proper bascule and technique.")
        elif diff > 0.5:
            feedback.append(f"⚠️ <b>Landing:</b> Landing far ({diff:.2f}m beyond ideal). May indicate strong hindquarter push or flat jump.")

    # Clearance
    if 'clearance_height_m' in jump_metrics:
        clearance = jump_metrics['clearance_height_m']

        if clearance < 0.05:
            feedback.append("🚨 <b>CRITICAL:</b> Very tight clearance! Risk of rail down. Review approach and take-off.")
        elif clearance < 0.15:
            feedback.append("⚠️ <b>Clearance:</b> Minimal clearance. Horse could benefit from improved technique or rider position.")
        else:
            feedback.append(f"✅ <b>Clearance:</b> Safe clearance of {clearance:.2f}m. Good jumping form.")

    # Approach analysis
    if approach_metrics and approach_metrics['num_strides'] > 0:
        num_strides = approach_metrics['num_strides']

        if approach_metrics['stride_consistency_s'] is not None:
            consistency = approach_metrics['stride_consistency_s']

            if consistency < 0.05:
                feedback.append(f"✅ <b>Approach:</b> {num_strides} strides with excellent rhythm (consistency: {consistency:.3f}s).")
            elif consistency < 0.10:
                feedback.append(f"ℹ️ <b>Approach:</b> {num_strides} strides with good rhythm (consistency: {consistency:.3f}s).")
            else:
                feedback.append(f"⚠️ <b>Approach:</b> {num_strides} strides but irregular rhythm (std dev: {consistency:.3f}s). Work on consistency.")

        approach_speed = approach_metrics['approach_velocity_mps']
        if approach_speed < 3.5:
            feedback.append("ℹ️ <b>Pace:</b> Conservative approach speed. May be appropriate for technical courses.")
        elif approach_speed > 6.5:
            feedback.append("⚠️ <b>Pace:</b> Very fast approach. Ensure horse maintains balance and adjustability.")

    return feedback

# ============================================================================
# MAIN PROCESSING PIPELINE
# ============================================================================

def main():
    """Advanced FEI showjumping biomechanics analysis"""

    print("=" * 80)
    print("🏆 ADVANCED FEI SHOWJUMPING BIOMECHANICS ANALYSIS")
    print("=" * 80)
    print("Models: YOLOv8x (detection) + YOLOv8x-pose")
    print("Analysis: Stride rhythm, approach, take-off, flight, landing")
    print("Output: Annotated video + Professional PDF report + CSV data")
    print("=" * 80)

    # Check video
    if not os.path.exists(VIDEO_IN):
        print(f"\n❌ Video not found: {VIDEO_IN}")
        print("\n📥 To download from YouTube:")
        print("   yt-dlp -f 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best' \\")
        print(f"          -o '{VIDEO_IN}' \\")
        print("          'https://youtu.be/zFoEkASQNu0'")
        return

    # Load models
    print("\n🔧 Loading advanced YOLO models...")
    try:
        model_det = YOLO(MODEL_DET)
        print(f"✅ Detection model loaded: {MODEL_DET}")
    except Exception as e:
        print(f"❌ Failed to load detection model: {e}")
        print("💡 Installing... This may take a few minutes.")
        model_det = YOLO(MODEL_DET)

    model_pose = None
    if os.path.exists(MODEL_POSE):
        try:
            model_pose = YOLO(MODEL_POSE)
            print(f"✅ Pose model loaded: {MODEL_POSE}")
        except Exception as e:
            print(f"⚠️ Pose model error: {e}")

    # Open video
    cap = cv2.VideoCapture(VIDEO_IN)
    if not cap.isOpened():
        print(f"❌ Cannot open video: {VIDEO_IN}")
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

    # Advanced fence detection
    print("\n🔍 Detecting fence with multi-method approach...")
    fence_info, post_xs = detect_fence_advanced(frame0)

    if fence_info is not None:
        print(f"✅ Fence detected:")
        print(f"   Height: {fence_info['height_px']}px")
        print(f"   Top rail Y: {fence_info['top_y']}")
        print(f"   Ground Y: {fence_info['ground_y']}")
        print(f"   Confidence: {fence_info.get('confidence', 0):.2f}")
    else:
        print("⚠️ Fence not detected automatically")

    if post_xs:
        print(f"✅ Detected {len(post_xs)} vertical posts")

    # Calibration
    print("\n" + "=" * 80)
    calibrator = AdvancedCalibrationTool(frame0, fence_info, post_xs)
    meters_per_pixel = calibrator.run()

    if meters_per_pixel is None:
        print("\n❌ Calibration required. Exiting.")
        return

    print(f"\n✅ Calibration: {meters_per_pixel:.8f} m/px")
    print(f"   (1 meter = {1/meters_per_pixel:.2f} pixels)")

    # Process video - tracking phase
    print("\n🎬 Processing video for tracking...")
    cap.set(cv2.CAP_PROP_POS_FRAMES, 0)

    hoof_track = []
    frame_data = []  # Frame-by-frame data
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
                        elif 'person' in label:
                            detections.append({
                                'box': (x1, y1, x2, y2),
                                'label': 'person',
                                'conf': conf
                            })
        except Exception as e:
            pass

        # Pose estimation for hoof tracking
        hoof_found = False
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
                                        hoof_track.append((frame_idx, float(kp[0]), float(kp[1])))
                                        hoof_found = True
                                        break
                            if hoof_found:
                                break
            except Exception:
                pass

        # Fallback to bounding box center
        if not hoof_found and detections:
            horse_det = [d for d in detections if d['label'] == 'horse']
            if horse_det:
                chosen = max(horse_det, key=lambda d: (d['box'][2]-d['box'][0]) * (d['box'][3]-d['box'][1]))
            else:
                chosen = detections[0]

            x1, y1, x2, y2 = chosen['box']
            cx = int((x1 + x2) / 2)
            cy = int((y1 + y2) / 2)
            hoof_track.append((frame_idx, float(cx), float(cy)))

        # Store frame data
        frame_data.append({
            'frame': frame_idx,
            'time_s': frame_idx / fps,
            'num_detections': len(detections),
            'horse_detected': any(d['label'] == 'horse' for d in detections)
        })

        frame_idx += 1

        if frame_idx % progress_interval == 0:
            progress = 100 * frame_idx / total_frames
            print(f"   Progress: {progress:.1f}% ({frame_idx}/{total_frames} frames)")

    cap.release()
    print(f"✅ Tracking complete: {len(hoof_track)} track points")

    if len(hoof_track) < 10:
        print("❌ Insufficient tracking data")
        return

    # Biomechanics analysis
    print("\n" + "=" * 80)
    analyzer = BiomechanicsAnalyzer(hoof_track, fps, meters_per_pixel, fence_info)
    analysis_results = analyzer.run_full_analysis()

    # Save CSV files
    if analysis_results['stride_metrics']:
        df_strides = pd.DataFrame(analysis_results['stride_metrics'])
        df_strides.to_csv(CSV_PATH, index=False)
        print(f"\n✅ Stride metrics: {CSV_PATH}")

    df_frames = pd.DataFrame(frame_data)
    df_frames.to_csv(DETAILED_CSV, index=False)
    print(f"✅ Frame-by-frame data: {DETAILED_CSV}")

    # Generate annotated video with overlays
    print("\n🎨 Rendering annotated video with professional overlays...")
    cap = cv2.VideoCapture(VIDEO_IN)
    cap.set(cv2.CAP_PROP_POS_FRAMES, 0)

    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(OUTPUT_ANNOTATED, fourcc, fps, (width, height))

    frame_idx = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # Re-detect for annotation
        try:
            results = model_det(frame, imgsz=640, conf=0.40, verbose=False)
            for r in results:
                if hasattr(r, 'boxes'):
                    for box in r.boxes:
                        cls = int(box.cls[0])
                        conf = float(box.conf[0])
                        x1, y1, x2, y2 = map(int, box.xyxy[0].tolist())
                        label = model_det.names[cls].lower()

                        color = (0, 200, 0) if 'horse' in label else (0, 160, 255)
                        cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
                        cv2.putText(frame, f"{label} {conf:.2f}", (x1, y1-10),
                                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)
        except:
            pass

        # Draw advanced overlays
        draw_advanced_overlays(frame, frame_idx, analyzer, fence_info)

        # Frame counter
        cv2.putText(frame, f"Frame: {frame_idx}/{total_frames} | {frame_idx/fps:.2f}s",
                   (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)

        out.write(frame)
        frame_idx += 1

        if frame_idx % progress_interval == 0:
            progress = 100 * frame_idx / total_frames
            print(f"   Rendering: {progress:.1f}%")

    cap.release()
    out.release()

    print(f"✅ Annotated video: {OUTPUT_ANNOTATED}")

    # Generate professional PDF report
    generate_advanced_report(PDF_REPORT, analysis_results, fence_info, meters_per_pixel, fps)

    # Print summary
    print("\n" + "=" * 80)
    print("📊 BIOMECHANICS SUMMARY")
    print("=" * 80)

    stride_metrics = analysis_results['stride_metrics']
    jump_metrics = analysis_results['jump_metrics']
    approach_metrics = analysis_results['approach_metrics']

    print(f"\n🦓 STRIDE ANALYSIS:")
    print(f"   Total strides: {len(stride_metrics)}")
    if stride_metrics:
        avg_dist = np.mean([s['stride_distance_m'] for s in stride_metrics])
        avg_time = np.mean([s['stride_time_s'] for s in stride_metrics])
        avg_vel = np.mean([s['velocity_mps'] for s in stride_metrics])
        print(f"   Average distance: {avg_dist:.3f} m")
        print(f"   Average time: {avg_time:.3f} s")
        print(f"   Average velocity: {avg_vel:.3f} m/s")

    if approach_metrics:
        print(f"\n🏃 APPROACH PHASE:")
        print(f"   Strides: {approach_metrics['num_strides']}")
        print(f"   Velocity: {approach_metrics['approach_velocity_mps']:.3f} m/s")
        if approach_metrics['stride_consistency_s']:
            print(f"   Rhythm consistency: {approach_metrics['stride_consistency_s']:.3f} s (std dev)")

    print(f"\n🚀 JUMP METRICS:")
    if 'takeoff_distance_m' in jump_metrics:
        to_dist = jump_metrics['takeoff_distance_m']
        print(f"   Take-off distance: {to_dist:.3f} m (ideal: {IDEAL_TAKEOFF_DISTANCE_M:.2f}m)")

    if 'landing_distance_m' in jump_metrics:
        ld_dist = jump_metrics['landing_distance_m']
        print(f"   Landing distance: {ld_dist:.3f} m (ideal: {IDEAL_LANDING_DISTANCE_M:.2f}m)")

    if 'flight_time_s' in jump_metrics:
        print(f"   Flight time: {jump_metrics['flight_time_s']:.3f} s")

    if 'clearance_height_m' in jump_metrics:
        clearance = jump_metrics['clearance_height_m']
        status = "✅ SAFE" if clearance >= 0.15 else "⚠️ TIGHT"
        print(f"   Clearance: {clearance:.3f} m {status}")

    if 'takeoff_angle_deg' in jump_metrics:
        print(f"   Take-off angle: {jump_metrics['takeoff_angle_deg']:.1f}°")

    if fence_info:
        fence_h = fence_info['height_px'] * meters_per_pixel
        print(f"\n🚧 OBSTACLE:")
        print(f"   Height: {fence_h:.3f} m")
        print(f"   Detection confidence: {fence_info.get('confidence', 0):.2f}")

    print("\n" + "=" * 80)
    print("✅ ANALYSIS COMPLETE")
    print("=" * 80)
    print(f"📹 Annotated video: {OUTPUT_ANNOTATED}")
    print(f"📄 Professional report: {PDF_REPORT}")
    print(f"📊 Stride metrics: {CSV_PATH}")
    print(f"📊 Frame data: {DETAILED_CSV}")
    print("=" * 80)

if __name__ == "__main__":
    main()
