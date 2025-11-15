#!/bin/bash

echo "============================================"
echo "🏆 FEI Showjumping Biomechanics Setup"
echo "============================================"
echo ""

# Create directories
echo "📁 Creating directories..."
mkdir -p vid
echo "✅ Created: vid/"
echo ""

# Check Python
echo "🐍 Checking Python installation..."
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version)
    echo "✅ $PYTHON_VERSION"
else
    echo "❌ Python 3 not found. Please install Python 3.8+"
    exit 1
fi
echo ""

# Install Python dependencies
echo "📦 Installing Python dependencies..."
echo "   This may take a few minutes (downloading YOLO models)..."
echo ""

pip3 install -r requirements_biomechanics.txt

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ Python dependencies installed"
else
    echo ""
    echo "⚠️  Some dependencies may have failed to install"
    echo "   Try manually: pip3 install ultralytics opencv-python numpy scipy pandas reportlab"
fi
echo ""

# Make scripts executable
echo "🔧 Making scripts executable..."
chmod +x download_fei_video.sh
chmod +x setup_biomechanics.sh
echo "✅ Scripts ready"
echo ""

# Check for CUDA/GPU
echo "🎮 Checking for GPU support..."
python3 -c "import torch; print('✅ GPU available:', torch.cuda.is_available())" 2>/dev/null || echo "ℹ️  CPU mode (GPU optional but faster)"
echo ""

# Summary
echo "============================================"
echo "✅ SETUP COMPLETE"
echo "============================================"
echo ""
echo "📥 Next Steps:"
echo ""
echo "1. Download FEI video:"
echo "   ./download_fei_video.sh"
echo ""
echo "2. Run biomechanics analysis:"
echo "   python3 horse_jump_biomechanics_advanced.py"
echo ""
echo "📚 Documentation: README_BIOMECHANICS.md"
echo ""
echo "============================================"
