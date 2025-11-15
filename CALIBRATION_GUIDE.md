# 📐 FEI Showjumping Calibration Quick Reference

## 🎯 Purpose
Convert pixels to real-world meters for accurate biomechanics measurements.

---

## ✅ Best Practices

### **For Side-View Videos (RECOMMENDED)**

**#1 BEST: Fence Height** ⭐⭐⭐⭐⭐
```
✅ Click: Ground → Top rail (vertical line)
📏 Standard heights:
   • Grand Prix: 1.50m - 1.60m
   • Nations Cup: 1.40m - 1.60m
   • CSI3*: 1.35m - 1.45m
   • CSI2*: 1.30m - 1.40m

💡 TIP: Most reliable for single-camera setups
⚠️  WARNING: Ensure you click truly vertical (not angled)
```

**#2 GOOD: Fence Width** ⭐⭐⭐⭐
```
✅ Click: Left post → Right post (horizontal)
📏 Standard widths:
   • Vertical jump: 1.00m - 1.50m
   • Square oxer: 1.20m - 1.50m
   • Wide oxer: 1.50m - 2.00m

💡 TIP: Use foreground fence to avoid perspective distortion
```

**#3 ACCEPTABLE: Arena Markers** ⭐⭐⭐
```
✅ Click: Between visible markers/letters
📏 Standard spacing:
   • Large arena: letters 6m apart
   • Small arena: 20m x 40m total

⚠️  WARNING: Only if markers are clearly visible
```

---

## 🚫 Common Mistakes

❌ **Using diagonal/angled distances**
   → Always use horizontal or vertical references

❌ **Choosing short distances (<50px)**
   → Longer distances = better accuracy

❌ **Ignoring perspective distortion**
   → Use objects in foreground, not background

❌ **Clicking on moving objects**
   → Use static elements (fence, posts, arena markers)

---

## 🎮 Calibration Interface Controls

| Key | Action |
|-----|--------|
| **Left Click** | Mark calibration point (2 total) |
| **R** | Reset points |
| **ESC** | Cancel calibration |

---

## 📊 Validation Check

After calibration, the system estimates fence height.

**Expected ranges:**
- ✅ **0.80m - 1.80m**: Realistic for competition
- ⚠️ **0.50m - 0.80m**: Possibly training/small fence
- ⚠️ **1.80m - 2.20m**: Very high (check calibration)
- ❌ **<0.50m or >2.20m**: Likely calibration error

If validation fails → press 'R' to reset and try again

---

## 🔍 Step-by-Step Example

### **Scenario: FEI Nations Cup Video**

**Step 1: Identify fence in frame**
```
The script shows the detected fence with:
• Yellow/red line = top rail
• Vertical line = height reference
• Yellow posts = detected vertical posts
```

**Step 2: Choose reference**
```
BEST OPTION: Fence height
• Look for the fence front vertical posts
• Note the ground level (often visible or estimated)
• Height will be ~1.40m - 1.60m for Nations Cup
```

**Step 3: Click two points**
```
• Click 1: Ground level at fence base
• Click 2: Top of the rail directly above

The system shows:
• Green line connecting your points
• Pixel distance (e.g., "142.5 pixels")
```

**Step 4: Enter real distance**
```
Prompt: "Enter REAL distance in meters:"

For Nations Cup fence:
• Type: 1.50
• Press Enter

If you see "Grand Prix" in video:
• Type: 1.60

If unsure:
• Start with 1.50 (common height)
• Check validation output
```

**Step 5: Validation**
```
System shows:
✅ CALIBRATION SUCCESS!
   Real distance: 1.500 m
   Pixel distance: 142.500 px
   Scale factor: 0.01052632 m/px

🔍 Validation: Estimated fence height = 1.52m
   ✅ Looks reasonable for FEI competition

If validation says: "⚠️ 3.45m - seems unusual"
→ You probably clicked wrong points! Press 'R' and retry
```

---

## 💡 Pro Tips

### **For Maximum Accuracy**

1. **Choose longest visible distance**
   - 100-200+ pixels is ideal
   - Avoid very short distances (<50px)

2. **Use foreground objects**
   - Closer to camera = less distortion
   - Background objects affected by perspective

3. **Prefer vertical over horizontal**
   - Fence height less affected by camera angle
   - Horizontal distances need truly perpendicular view

4. **Verify with multiple references**
   - Calibrate with fence height
   - Mentally check: "Does the arena width look ~20m?"
   - If estimates seem off, recalibrate

5. **Consider camera position**
   - Side view: fence height is best
   - Angled view: horizontal references better
   - Front view: calibration very challenging

### **For FEI Video Analysis**

**Most FEI footage has:**
- 📏 Fence heights: 1.40m - 1.60m (check event class)
- 📏 Oxer widths: 1.50m - 2.00m (spreads)
- 📏 Vertical widths: 1.20m - 1.50m
- 📏 Arena: 20m x 60m or 20m x 40m

**Quick reference by competition level:**
```
CSI1*:  1.30m - 1.35m
CSI2*:  1.30m - 1.40m
CSI3*:  1.35m - 1.45m
CSI4*:  1.40m - 1.50m
CSI5*:  1.45m - 1.60m
Grand Prix: 1.50m - 1.60m
Nations Cup: 1.40m - 1.60m
```

---

## 🧪 Testing Your Calibration

After running analysis, check if results make sense:

**Stride Distance:**
- ✅ Expected: 2.8m - 3.8m (canter stride)
- ❌ Too small (<2m): calibration overestimated scale
- ❌ Too large (>5m): calibration underestimated scale

**Horse Velocity:**
- ✅ Expected: 4m/s - 6m/s (competition pace)
- ❌ Too slow (<2m/s): calibration error
- ❌ Too fast (>10m/s): calibration error

**Take-off Distance:**
- ✅ Expected: 1.5m - 2.5m from fence
- ❌ Unusual (<1m or >3m): check calibration

If biomechanics results seem unrealistic → recalibrate!

---

## 📞 Need Help?

**Calibration seems wrong?**

1. Check validation message (fence height estimate)
2. Try different reference points
3. Use fence height if possible (most reliable)
4. Ensure points are truly horizontal/vertical
5. Avoid angled measurements

**Still having issues?**

- Review video quality (is fence clearly visible?)
- Try different frame (pause video at different time)
- Check if fence is actually standard height
- Consider that training fences may be lower than competition

---

## 📚 Summary

| Reference | Reliability | When to Use |
|-----------|-------------|-------------|
| **Fence height** | ⭐⭐⭐⭐⭐ | Always (side view) |
| **Fence width** | ⭐⭐⭐⭐ | Clear post visibility |
| **Arena markers** | ⭐⭐⭐ | No fence in frame |
| **Known objects** | ⭐⭐ | Last resort |

**Remember: Garbage in = Garbage out!**
Spend time on good calibration → Get accurate results 🎯
