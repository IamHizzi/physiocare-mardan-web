#!/bin/bash

# Download FEI Showjumping Video from YouTube
# Video: Only 1 penalty! Ireland relegate BEL into 2nd | Longines FEI Jumping Nations Cup™ 2019 Final

echo "============================================"
echo "Downloading FEI Showjumping Video"
echo "============================================"

# Create video directory if it doesn't exist
mkdir -p vid

# Video URL
VIDEO_URL="https://youtu.be/zFoEkASQNu0"

# Check if yt-dlp is installed
if ! command -v yt-dlp &> /dev/null; then
    echo "❌ yt-dlp not found. Installing..."

    # Try pip install
    if command -v pip3 &> /dev/null; then
        pip3 install yt-dlp
    elif command -v pip &> /dev/null; then
        pip install yt-dlp
    else
        echo "❌ pip not found. Please install yt-dlp manually:"
        echo "   pip install yt-dlp"
        exit 1
    fi
fi

echo "✅ yt-dlp found"
echo ""
echo "📥 Downloading video..."
echo "   URL: $VIDEO_URL"
echo "   Output: vid/fei_showjumping_uk.mp4"
echo ""

# Download the video
yt-dlp -f 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best' \
       -o 'vid/fei_showjumping_uk.mp4' \
       "$VIDEO_URL"

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ Download complete!"
    echo ""
    echo "📊 Video info:"
    ffprobe -v error -show_entries format=duration,size,bit_rate \
            -show_entries stream=width,height,r_frame_rate \
            -of default=noprint_wrappers=1 \
            vid/fei_showjumping_uk.mp4 2>/dev/null || \
    echo "   File: vid/fei_showjumping_uk.mp4"
    echo ""
    echo "🚀 Ready to run analysis!"
    echo "   python horse_jump_biomechanics_advanced.py"
else
    echo ""
    echo "❌ Download failed"
    echo ""
    echo "💡 Manual download options:"
    echo "   1. Visit: https://youtu.be/zFoEkASQNu0"
    echo "   2. Download the video manually"
    echo "   3. Save as: vid/fei_showjumping_uk.mp4"
    exit 1
fi
