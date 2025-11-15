# 🚀 FEI Showjumping Biomechanics - Quick Start

**Get started in 3 simple steps!**

---

## ⚡ 3-Step Quick Start

### **Step 1: Setup** (5-10 minutes)

```bash
# Run automated setup
./setup_biomechanics.sh
```

This will:
- ✅ Create necessary directories
- ✅ Install Python dependencies
- ✅ Download YOLO models (auto on first run)
- ✅ Check GPU availability

---

### **Step 2: Download Video** (2-5 minutes)

```bash
# Download FEI Nations Cup video
./download_fei_video.sh
```

Or manually download from: https://youtu.be/zFoEkASQNu0
Save as: `vid/fei_showjumping_uk.mp4`

---

### **Step 3: Run Analysis** (5-15 minutes depending on hardware)

```bash
# Run the biomechanics analysis
python3 horse_jump_biomechanics_advanced.py
```

**What happens:**
1. ✅ Load advanced YOLO models
2. ✅ Detect fence in first frame
3. ✅ Interactive calibration (click 2 points, enter real distance)
4. ✅ Process video frame-by-frame
5. ✅ Detect strides, take-off, landing
6. ✅ Generate annotated video + PDF report + CSV data

---

## 🎮 Interactive Calibration

When the calibration window appears:

**For FEI video (fence height method - RECOMMENDED):**
1. Click on **ground level** at fence base
2. Click on **top of rail** directly above (vertical line)
3. Enter real distance: **1.50** (meters for Nations Cup fence)
4. Press Enter

**Controls:**
- **Left Click**: Mark point
- **R**: Reset points
- **ESC**: Cancel

**Validation:**
- System shows estimated fence height
- Should be 1.0m - 1.8m for showjumping
- If not, press 'R' and try again

---

## 📦 Output Files

After analysis completes, check `vid/` folder:

```
vid/
├── fei_annotated_advanced.mp4      ← Watch this! Color-coded overlays
├── fei_biomechanics_report.pdf     ← Read this! Professional analysis
├── fei_stride_metrics.csv          ← Import to Excel/Python
└── fei_frame_by_frame.csv          ← Detailed frame data
```

---

## 📊 Understanding Results

### **In the Annotated Video:**

🟢 **Green circles** = Take-off points
🔵 **Blue circles** = Landing points
🟡 **Yellow dots** = Stride markers
🟣 **Magenta line** = Flight trajectory
🔴 **Red line** = Fence/obstacle

### **In the PDF Report:**

- Executive summary table
- Stride analysis (distance, time, velocity)
- Approach analysis (rhythm, consistency)
- Jump metrics (take-off, landing, flight time, clearance)
- Professional coaching feedback

### **Typical Values:**

| Metric | Good Range | Notes |
|--------|------------|-------|
| Stride Distance | 2.8m - 3.8m | Canter stride |
| Velocity | 4.0m/s - 6.0m/s | Competition pace |
| Take-off Distance | 1.7m - 2.3m | From fence center |
| Landing Distance | 2.2m - 2.8m | From fence center |
| Clearance | ≥ 0.15m | Safety margin |

---

## 🧪 Test Your Setup

Before running full analysis:

```bash
# Check if everything is installed correctly
./test_setup.py
```

This validates:
- ✅ Python version
- ✅ Required packages
- ✅ YOLO models
- ✅ Video file
- ✅ GPU availability

---

## 🐛 Quick Troubleshooting

### **"Cannot open video"**
```bash
# Re-download video
./download_fei_video.sh
```

### **"Module not found"**
```bash
# Reinstall dependencies
pip3 install -r requirements_biomechanics.txt
```

### **"Calibration failed"**
- Try fence height (ground → top rail, enter 1.50m)
- Ensure you click vertically (not diagonally)
- Check CALIBRATION_GUIDE.md for details

### **"Fence not detected"**
- The script still works! Use any known distance for calibration
- Manual calibration is very accurate

---

## 📚 Full Documentation

- **README_BIOMECHANICS.md** - Complete documentation
- **CALIBRATION_GUIDE.md** - Detailed calibration help
- **test_setup.py** - Environment validation

---

## 💡 Pro Tips

1. **First time?**
   - Run `test_setup.py` first
   - Use fence height for calibration (most reliable)
   - Start with the included FEI video

2. **Better results?**
   - Use high-quality video (1080p+)
   - Side view angle is best
   - Good lighting conditions

3. **Faster processing?**
   - GPU recommended (10x faster)
   - Reduce video resolution for testing
   - Use smaller models: `yolov8m.pt` instead of `yolov8x.pt`

4. **Own videos?**
   - Place video in `vid/` folder
   - Update `VIDEO_IN` path in script
   - Follow same calibration process

---

## 🎯 Expected Timeline

| Step | Time | Hardware |
|------|------|----------|
| Setup | 5-10 min | One-time |
| Download video | 2-5 min | One-time |
| First run (with model download) | 10-15 min | GPU / 30-45 min CPU |
| Subsequent runs | 3-5 min | GPU / 10-20 min CPU |
| Review results | 5-10 min | - |

**Total first-time: ~30 minutes (GPU) or ~60 minutes (CPU)**
**Subsequent: ~10 minutes (GPU) or ~20 minutes (CPU)**

---

## ✅ Success Checklist

- [ ] Setup completed (`./setup_biomechanics.sh`)
- [ ] Video downloaded (`vid/fei_showjumping_uk.mp4` exists)
- [ ] Test passed (`./test_setup.py` shows all green)
- [ ] Analysis run (script completed without errors)
- [ ] Output files generated (video, PDF, CSVs in `vid/`)
- [ ] Results reviewed (watched video, read PDF)

---

## 🆘 Need Help?

**Check these in order:**

1. Run `./test_setup.py` - identifies most issues
2. Read error messages - usually very specific
3. Check `README_BIOMECHANICS.md` - comprehensive troubleshooting
4. Review `CALIBRATION_GUIDE.md` - if calibration issues
5. Verify video file - must be readable by OpenCV

---

## 🏆 You're Ready!

```bash
# One command to rule them all:
./setup_biomechanics.sh && ./download_fei_video.sh && python3 horse_jump_biomechanics_advanced.py
```

**Sit back and watch the AI analyze FEI showjumping!** 🐴🚀

---

**Questions? Check README_BIOMECHANICS.md for full documentation.**
