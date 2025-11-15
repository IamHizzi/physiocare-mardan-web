#!/usr/bin/env python3
"""
Test and validate the FEI Biomechanics Analysis environment setup.

This script checks:
- Python version
- Required packages
- YOLO models
- Video file
- Directory structure
"""

import sys
import os
from importlib import import_module

print("=" * 80)
print("🧪 FEI Showjumping Biomechanics - Environment Test")
print("=" * 80)
print()

# Track overall status
all_passed = True

# ============================================================================
# 1. Python Version Check
# ============================================================================
print("1️⃣  Python Version Check")
print("-" * 80)

python_version = sys.version_info
print(f"   Python version: {python_version.major}.{python_version.minor}.{python_version.micro}")

if python_version >= (3, 8):
    print("   ✅ Python version OK (3.8+)")
else:
    print("   ❌ Python version too old (need 3.8+)")
    all_passed = False

print()

# ============================================================================
# 2. Required Packages
# ============================================================================
print("2️⃣  Required Packages Check")
print("-" * 80)

required_packages = {
    'cv2': 'opencv-python',
    'numpy': 'numpy',
    'scipy': 'scipy',
    'pandas': 'pandas',
    'ultralytics': 'ultralytics',
    'torch': 'torch',
    'reportlab': 'reportlab'
}

packages_ok = True

for module_name, package_name in required_packages.items():
    try:
        mod = import_module(module_name)
        version = getattr(mod, '__version__', 'unknown')
        print(f"   ✅ {package_name:20s} - version {version}")
    except ImportError:
        print(f"   ❌ {package_name:20s} - NOT INSTALLED")
        packages_ok = False
        all_passed = False

if packages_ok:
    print("\n   ✅ All packages installed")
else:
    print("\n   ❌ Some packages missing")
    print("   💡 Install with: pip install -r requirements_biomechanics.txt")

print()

# ============================================================================
# 3. YOLO Models Check
# ============================================================================
print("3️⃣  YOLO Models Check")
print("-" * 80)

models_to_check = [
    "yolov8x.pt",
    "yolov8x-pose.pt"
]

models_ok = True

try:
    from ultralytics import YOLO

    for model_name in models_to_check:
        try:
            # Try to load model (will download if not present)
            print(f"   Checking {model_name}...", end=" ")
            model = YOLO(model_name)
            print("✅")
        except Exception as e:
            print(f"❌ - {str(e)[:50]}")
            models_ok = False
            all_passed = False

    if models_ok:
        print("\n   ✅ All YOLO models available")
    else:
        print("\n   ⚠️  Some models unavailable (will auto-download on first run)")

except ImportError:
    print("   ❌ Ultralytics not installed")
    models_ok = False
    all_passed = False

print()

# ============================================================================
# 4. GPU/CUDA Check
# ============================================================================
print("4️⃣  GPU/CUDA Check")
print("-" * 80)

try:
    import torch

    if torch.cuda.is_available():
        gpu_count = torch.cuda.device_count()
        gpu_name = torch.cuda.get_device_name(0)
        print(f"   ✅ GPU available: {gpu_name}")
        print(f"   ✅ CUDA version: {torch.version.cuda}")
        print(f"   ✅ GPU count: {gpu_count}")
        print("\n   🚀 Hardware acceleration enabled!")
    else:
        print("   ℹ️  No GPU detected - using CPU mode")
        print("   ℹ️  Processing will be slower but still functional")

except Exception as e:
    print(f"   ⚠️  Cannot check GPU: {e}")

print()

# ============================================================================
# 5. Directory Structure
# ============================================================================
print("5️⃣  Directory Structure Check")
print("-" * 80)

required_dirs = ['vid']
dirs_ok = True

for dir_name in required_dirs:
    if os.path.exists(dir_name) and os.path.isdir(dir_name):
        print(f"   ✅ {dir_name}/ exists")
    else:
        print(f"   ❌ {dir_name}/ missing")
        dirs_ok = False
        all_passed = False

if dirs_ok:
    print("\n   ✅ All directories present")
else:
    print("\n   ❌ Missing directories")
    print("   💡 Run: mkdir -p vid")

print()

# ============================================================================
# 6. Video File Check
# ============================================================================
print("6️⃣  Video File Check")
print("-" * 80)

video_path = "vid/fei_showjumping_uk.mp4"

if os.path.exists(video_path):
    file_size = os.path.getsize(video_path) / (1024 * 1024)  # MB
    print(f"   ✅ Video file found: {video_path}")
    print(f"   ✅ File size: {file_size:.2f} MB")

    # Try to open with OpenCV
    try:
        import cv2
        cap = cv2.VideoCapture(video_path)

        if cap.isOpened():
            fps = cap.get(cv2.CAP_PROP_FPS)
            width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
            height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
            frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

            print(f"   ✅ Video readable: {width}x{height} @ {fps:.1f}fps")
            print(f"   ✅ Total frames: {frames}")

            cap.release()
        else:
            print("   ⚠️  Video exists but cannot be opened")

    except Exception as e:
        print(f"   ⚠️  Cannot validate video: {e}")

else:
    print(f"   ❌ Video not found: {video_path}")
    print("\n   💡 Download with: ./download_fei_video.sh")
    print("   💡 Or manually from: https://youtu.be/zFoEkASQNu0")

print()

# ============================================================================
# 7. Script Files Check
# ============================================================================
print("7️⃣  Script Files Check")
print("-" * 80)

required_files = [
    "horse_jump_biomechanics_advanced.py",
    "download_fei_video.sh",
    "setup_biomechanics.sh",
    "requirements_biomechanics.txt",
    "README_BIOMECHANICS.md",
    "CALIBRATION_GUIDE.md"
]

files_ok = True

for file_name in required_files:
    if os.path.exists(file_name):
        size = os.path.getsize(file_name) / 1024  # KB
        print(f"   ✅ {file_name:45s} ({size:.1f} KB)")
    else:
        print(f"   ❌ {file_name:45s} - MISSING")
        files_ok = False

if files_ok:
    print("\n   ✅ All script files present")

print()

# ============================================================================
# Summary
# ============================================================================
print("=" * 80)
print("📊 SUMMARY")
print("=" * 80)
print()

if all_passed:
    print("✅ ✅ ✅  ALL CHECKS PASSED! ✅ ✅ ✅")
    print()
    print("🚀 System is ready for biomechanics analysis!")
    print()
    print("Next steps:")
    print("   1. Ensure video is downloaded: ./download_fei_video.sh")
    print("   2. Run analysis: python3 horse_jump_biomechanics_advanced.py")
    print()
else:
    print("⚠️  SOME CHECKS FAILED")
    print()
    print("Please review the errors above and:")
    print("   1. Install missing packages: pip install -r requirements_biomechanics.txt")
    print("   2. Create missing directories: mkdir -p vid")
    print("   3. Download video: ./download_fei_video.sh")
    print()

print("=" * 80)
print()

print("📚 Documentation:")
print("   • README_BIOMECHANICS.md - Full documentation")
print("   • CALIBRATION_GUIDE.md - Calibration reference")
print()

print("💡 Need help? Check README_BIOMECHANICS.md for troubleshooting")
print()

sys.exit(0 if all_passed else 1)
