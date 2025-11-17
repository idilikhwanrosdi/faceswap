# FaceSwap Quick Reference Guide

## Command Examples

### Extract Faces from Video
```bash
python faceswap.py extract -i input_video.mp4 -o ./extracted_faces
```

### Train Model on Two Face Sets
```bash
python faceswap.py train -A ./faces_person_a -B ./faces_person_b -m ./my_model -p
```

### Convert Video Using Trained Model
```bash
python faceswap.py convert -i source_video.mp4 -o ./output -m ./my_model
```

### Launch GUI
```bash
python faceswap.py gui
```

## Three-Stage FaceSwap Process

```
Stage 1: EXTRACT
Input:  Raw images/videos
Action: Detect faces → Align faces → Generate masks → Save as PNG + alignments
Output: Extracted face images + alignments metadata

Stage 2: TRAIN
Input:  Aligned faces of Person A & Person B
Action: Train neural network to transform A into B
Output: Trained model weights

Stage 3: CONVERT
Input:  Source video/images + Trained model
Action: Apply model to swap faces + post-process
Output: Converted video/images with face swaps
```

## Key File Locations

### Main Entry Points
```
/home/user/faceswap/
├── faceswap.py          # Main CLI (extract, train, convert, gui)
├── tools.py             # Utility tools (alignments, effmpeg, mask, etc.)
```

### CLI & Arguments
```
lib/cli/
├── args.py              # Global arguments parser
├── args_extract_convert.py  # Extract/Convert arguments
├── args_train.py        # Train arguments
├── launcher.py          # ScriptExecutor (routes to scripts)
```

### Main Scripts (Entry Points for Processing)
```
scripts/
├── extract.py           # Face extraction
├── train.py             # Model training
├── convert.py           # Face conversion
├── gui.py               # GUI launcher
├── fsmedia.py           # Media handling
```

### Core Libraries
```
lib/
├── align/               # Face alignment/detection data
│   ├── alignments.py    # Alignment metadata management
│   ├── aligned_face.py  # Aligned face representation
│   └── detected_face.py # Face detection representation
├── model/               # Neural network components
│   ├── session.py       # TensorFlow session/model loading
│   ├── nn_blocks.py     # Neural network building blocks
│   ├── networks/        # Pre-built architectures
│   ├── losses/          # Custom loss functions
│   └── normalization.py # Normalization layers
├── convert.py           # Face swapping coordination
├── config.py            # Configuration management (INI files)
├── image.py             # Image I/O and processing
├── multithreading.py    # Thread pool management
├── logger.py            # Logging system
└── utils.py             # Utility functions
```

### Plugin System (Extensible)
```
plugins/
├── extract/
│   ├── detect/          # Face detectors
│   │   ├── cv2_dnn
│   │   ├── mtcnn
│   │   └── s3fd
│   ├── align/           # Face aligners
│   │   ├── cv2_dnn
│   │   ├── fan
│   │   └── external
│   ├── mask/            # Mask generators
│   │   ├── components
│   │   ├── extended
│   │   ├── bisenet_fp
│   │   ├── unet_dfl
│   │   └── vgg_*
│   └── recognition/     # Face recognition
│       └── vgg_face2
│
├── train/
│   ├── model/           # Training models
│   │   ├── phaze_a      # Latest state-of-art
│   │   ├── dfl_sae      # DFL SAE HD
│   │   ├── dfaker       # Lightweight
│   │   ├── villain      # GAN-based
│   │   └── ... (others)
│   └── trainer/         # Training strategies
│       ├── progressive
│       └── dualoptimizer
│
└── convert/
    ├── writer/          # Output formats
    │   ├── ffmpeg
    │   ├── opencv
    │   ├── pillow
    │   └── patch
    ├── color/           # Color adjustment
    ├── mask/            # Mask blending
    └── scaling/         # Face upscaling
```

### Configuration
```
config/                   # Generated on first run
├── extract.ini
├── train.ini
└── convert.ini
```

### GUI (Tkinter)
```
lib/gui/
├── command.py           # Command execution wrapper
├── options.py           # Options/settings
├── display_command.py   # Display output
├── display_graph.py     # Training visualization
├── popup_configure.py   # Configuration dialog
└── project.py           # Project management
```

### Utility Tools
```
tools/
├── alignments/          # Alignment file management
├── effmpeg/             # Video frame operations
├── manual/              # Manual face editing
├── mask/                # Mask manipulation
├── model/               # Model utilities
├── preview/             # Training preview viewer
└── sort/                # Image sorting/filtering
```

## Important Concepts

### Alignment Format
Alignment files (`.fsa` format, serialized JSON/pickle) contain:
- Frame metadata (filename)
- Detected faces per frame:
  - Bounding box: x, y, w, h
  - Facial landmarks: 68 points (x, y)
  - Masks: component, extended, etc.
  - Face identity: VGGFace2 embeddings (optional)
- Video metadata: timestamps, keyframes

### Model Storage
Each model directory contains:
- `model.h5` or `model.pkl` - Weights
- `model.json` - Architecture/config
- `*.bk` - Automatic backups
- `state.pkl` - Training state

### Plugin Discovery
Plugins are dynamically loaded from `plugins/` subdirectories:
- Detector classes must inherit from `Detector`
- Aligner classes must inherit from `Aligner`
- Masker classes must inherit from `Masker`
- Model classes must inherit from `ModelBase`
- Trainer classes must inherit from `TrainerBase`

## Configuration System

Configuration is INI-based and auto-generated:
```ini
[plugin_name]
option1 = value1
option2 = value2
```

Each plugin can define its own config in `*_defaults.py` files.

## Multi-Threading Architecture

- `lib/multithreading.py`: Thread pool management
- `lib/queue_manager.py`: Queue coordination
- Processes frames in batches across multiple threads
- Typical queue flow: Input → Processors → Output

## Technology Stack Summary

| Component | Technology |
|-----------|-----------|
| Language | Python 3.10+ |
| Deep Learning | TensorFlow 2.10.x + Keras |
| Computer Vision | OpenCV, Pillow |
| Numerical | NumPy, SciPy, scikit-learn |
| Video | FFmpeg, imageio |
| GUI | Tkinter |
| GPU Support | CUDA/cuDNN, ROCm, Metal, DirectML |

## Performance Tips

1. **Use GPU**: Significantly faster than CPU
2. **Batch Processing**: Extract/Convert use batches
3. **Thread Count**: Adjust -j parameter for convert
4. **Image Size**: Smaller images extract/convert faster
5. **Model Selection**: Lighter models train faster but lower quality

## Common Issues & Solutions

### Face Not Detected
- Try different detector: `--detector mtcnn` or `--detector s3fd`
- Rotate images: `--rotate-images`
- Lower minimum size: `--min-size 20`

### Poor Conversion Quality
- Train longer (more iterations)
- Use more training data (500-5000 faces per person)
- Try different model: `--model phaze_a`, `--model dfl_sae`
- Adjust post-processing: color, mask, scaling options

### Training Too Slow
- Check GPU is being used: `nvidia-smi`
- Reduce batch size in config
- Use smaller image inputs
- Try lightweight model: `--model dfaker`

### Out of Memory
- Reduce batch size in config
- Use smaller images
- Exclude GPUs: `-X 1` (if multiple GPUs available)
- Enable single-process mode: `-sp`

## Important Parameters

### Extract
- `-d/--detector`: cv2_dnn (fast), mtcnn (accurate), s3fd
- `-a/--aligner`: cv2_dnn, fan (accurate)
- `-M/--masker`: components, extended, bisenet_fp, unet_dfl
- `-r/--rotate-images`: Find faces at different angles
- `-min/--min-size`: Minimum face size in pixels

### Train
- `-mo/--model`: phaze_a, dfl_sae, dfaker, villain, realface, lightweight
- `-t/--trainer`: progressive, dualoptimizer
- `-p/--preview`: Enable training preview
- Config files: extract.ini, train.ini for plugin parameters

### Convert
- `-w/--writer`: ffmpeg (video), opencv, pillow, patch (direct)
- `-c/--color-adjustment`: match-hist, seamless-clone
- `-M/--mask-type`: none, components, extended
- `-sc/--scaling`: none, cv2-interpolate, lsb
- `-j/--jobs`: Number of parallel processing threads

## Web Interface Opportunities

When building a web interface, expose:
1. Process management (start/stop/pause)
2. File upload/download for inputs and models
3. Real-time progress tracking
4. Configuration via web forms (replaces INI files)
5. Training visualization (loss graphs, preview images)
6. Model management and metadata
7. Alignment preview and editing
8. GPU/CPU usage monitoring

## Further Documentation

- Main documentation: `README.md`, `USAGE.md`, `INSTALL.md`
- Full overview: `FACESWAP_CODEBASE_OVERVIEW.md`
- Architecture diagram: `ARCHITECTURE_DIAGRAM.txt`

