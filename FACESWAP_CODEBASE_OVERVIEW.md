# FaceSwap Repository - Comprehensive Overview

## 1. PROJECT DESCRIPTION

**FaceSwap** is a deep learning tool that uses neural networks to detect and swap faces in images and videos. It leverages TensorFlow 2.10 for model training and inference.

### Key Ethical Statement:
- Not for creating inappropriate content
- Not for changing faces without consent
- For experimentation, learning, social/political commentary, and movies

## 2. MAIN FUNCTIONALITY & FEATURES

### Core Workflows (Three-Stage Process):

#### 1. **Extract** - Face Detection & Alignment
- Detects faces in images/videos
- Aligns faces using facial landmarks (68 points)
- Generates masks for face regions
- Outputs: Aligned face PNG images + alignments JSON file
- Command: `python faceswap.py extract -i <input> -o <output>`

#### 2. **Train** - Model Training
- Trains a neural network model on two sets of faces (Source A vs Source B)
- Learns to transform one face into another
- Supports multiple model architectures (Phaze-A, DFL-SAE, DFaker, Villain, etc.)
- Generates checkpoints and backups during training
- Command: `python faceswap.py train -A <faces_a> -B <faces_b> -m <model_dir>`

#### 3. **Convert** - Face Swapping
- Applies trained model to swap faces in source images/videos
- Post-processing: color matching, blending, masking, scaling
- Command: `python faceswap.py convert -i <input> -o <output> -m <model>`

#### 4. **GUI** - Desktop Interface
- Tkinter-based graphical interface
- Wraps all three main commands with user-friendly controls
- Real-time preview capability during training
- Command: `python faceswap.py gui`

## 3. CURRENT ARCHITECTURE & ENTRY POINTS

### Entry Points:

**Main Script:** `/home/user/faceswap/faceswap.py`
- Parses subcommands: extract, train, convert, gui
- Routes to appropriate handler via argument parsers
- Sets up logging and error handling

**Tools Script:** `/home/user/faceswap/tools.py`
- Additional utility tools (not main workflows)
- Tools directory: `/home/user/faceswap/tools/`
  - alignments: Alignment file management
  - effmpeg: Video frame extraction/assembly
  - manual: Manual face editor
  - mask: Mask manipulation
  - model: Model utilities
  - preview: Training preview viewer
  - sort: Image sorting/filtering

### Architecture Layers:

```
CLI Arguments (lib/cli/)
    ↓
Script Launcher (lib/cli/launcher.py - ScriptExecutor)
    ↓
Main Scripts (scripts/)
    ├── extract.py (Extract class)
    ├── train.py (Train class)
    ├── convert.py (Convert class)
    └── gui.py (FaceswapGui class)
    ↓
Core Libraries (lib/)
    ├── align/ - Face alignment & detection
    ├── model/ - Neural network components
    ├── training/ - Training utilities
    ├── config.py - Configuration management
    └── convert.py - Conversion orchestration
    ↓
Plugins (plugins/)
    ├── extract/ - Detection, alignment, masks
    ├── train/ - Training models & trainers
    └── convert/ - Color, mask, scaling, writers
```

## 4. COMMAND-LINE INTERFACES & CAPABILITIES

### Global Options (all commands):
```
-X, --exclude-gpus: Exclude specific GPUs
-C, --configfile: Custom config file path
-L, --loglevel: Set log level (INFO, VERBOSE, DEBUG, TRACE)
-F, --logfile: Log file output path
```

### Extract Command Options:
```
Core:
  -i, --input-dir: Input directory/video (required)
  -o, --output-dir: Output directory for extracted faces (required)
  -p, --alignments: Path to alignments file (optional)

Detection:
  -d, --detector: Face detector plugin (cv2_dnn, mtcnn, s3fd)
  -a, --aligner: Face alignment plugin (cv2_dnn, external, fan)
  -M, --masker: Mask generation plugins (components, extended, bisenet_fp, etc.)
  -r, --rotate-images: Rotate images to find faces at different angles
  -re, --re-feed: Re-feed detected faces for better alignment
  -ral, --re-align: Re-align faces for better accuracy

Filtering:
  -id, --identity: Filter by face identity
  -f, --filter: Filter by face hash/similarity
  -nf, --nfilter: Negate filter

Processing:
  -n, --normalization: Normalization method
  -min, --min-size: Minimum face size in pixels
  -b, --batch-mode: Process multiple inputs in batch
  -sp, --singleprocess: Disable multi-threading
```

### Train Command Options:
```
Core:
  -A, --input-a: Directory of source faces (required)
  -B, --input-b: Directory of target faces (required)
  -m, --model-dir: Model directory (required)

Model Selection:
  -t, --trainer: Trainer plugin (progressive, dualoptimizer)
  -mo, --model: Model type (phaze_a, dfl_sae, dfaker, villain, etc.)

Training Control:
  -p, --preview: Show live preview during training
  -s, --summary: Display model summary and exit
  -l, --logfile: Log file path
  -ss, --save-snapshot: Save snapshot interval

Model Configuration:
  -pm, --preview-model: Preview specific model checkpoint
  -ch, --custom-model-path: Custom model path for training
```

### Convert Command Options:
```
Core:
  -i, --input-dir: Input video/images directory (required)
  -o, --output-dir: Output directory (required)
  -m, --model-dir: Trained model directory (required)

Post-Processing:
  -w, --writer: Output writer (ffmpeg, opencv, pillow, patch)
  -c, --color-adjustment: Color adjustment (none, match-hist, seamless-clone)
  -sc, --scaling: Face upscaling (none, lsb, cv2-interpolate)
  -M, --mask-type: Mask type (none, extended, components)
  -b, --blend-mode: Blending mode (blend, seamless, normalized)
  
Conversion Control:
  -f, --frame-filter: Process specific frames
  -s, --swap: Alternative swap mode
  -sp, --singleprocess: Disable multi-threading
  -j, --jobs: Number of parallel jobs
```

## 5. KEY MODULES & THEIR PURPOSES

### `/lib/align/` - Face Detection & Alignment
- `alignments.py`: Load/save alignment metadata (face positions, landmarks, masks)
- `aligned_face.py`: Represents aligned face with affine transformation
- `detected_face.py`: Raw detected face bounding boxes
- `aligned_mask.py`: Face masks for blending
- `pose.py`: Head pose estimation

### `/lib/model/` - Deep Learning Components
- `session.py`: TensorFlow session management & model loading
- `nn_blocks.py`: Custom neural network building blocks
- `networks/`: Pre-built network architectures (ViT, ResNet, etc.)
- `losses/`: Custom loss functions (perceptual, feature, GAN)
- `normalization.py`: Normalization layers
- `optimizers.py`: Custom optimizers

### `/lib/` - Core Libraries
- `convert.py`: Coordinates face swapping & post-processing
- `config.py`: Configuration file management (INI-based)
- `image.py`: Image I/O, encoding, manipulation
- `multithreading.py`: Thread pool management
- `queue_manager.py`: Thread-safe queue management
- `serializer.py`: Alignment file serialization (JSON/pickle)
- `logger.py`: Logging system
- `utils.py`: Utility functions

### `/plugins/` - Plugin Architecture

#### Extract Plugins (`plugins/extract/`):
- **Detect/**: Face detection algorithms
  - `cv2_dnn`: OpenCV DNN detector (fast, lightweight)
  - `mtcnn`: MTCNN detector (accurate, slow)
  - `s3fd`: S3FD detector
  
- **Align/**: Face alignment
  - `cv2_dnn`: OpenCV alignment
  - `external`: External library
  - `fan`: Face Alignment Network
  
- **Mask/**: Mask generation
  - `components`: Face component masks (eyes, nose, mouth)
  - `extended`: Extended masks
  - `bisenet_fp`: BiSeNet-based masks
  - `unet_dfl`: U-Net DFL masks
  - `vgg_clear`: VGG-based clear masks
  - `vgg_obstructed`: VGG-based obstructed masks

#### Train Plugins (`plugins/train/`):
- **Model/**: Encoder-Decoder-based models
  - `phaze_a`: State-of-art Phaze-A model (many encoders)
  - `dfl_sae`: DFL SAE HD model
  - `dfaker`: Lightweight DFaker model
  - `villain`: Villain model (GAN-based)
  - `realface`: RealFace model
  - `unbalanced`: Unbalanced model
  - `lightweight`: Lightweight variant
  - `original`: Original model

- **Trainer/**: Training strategies
  - `progressive`: Progressive training
  - `dualoptimizer`: Dual optimizer training

#### Convert Plugins (`plugins/convert/`):
- **Writer/**: Output formats
  - `ffmpeg`: Video output via FFmpeg
  - `opencv`: Image sequence via OpenCV
  - `pillow`: Image output via Pillow
  - `patch`: Direct frame patching
  
- **Color/**: Color adjustment
  - `match_hist`: Histogram matching
  - `seamless_clone`: Seamless blending
  
- **Mask/**: Mask blending
  - `mask_blend`: Blending with masks
  
- **Scaling/**: Face upscaling
  - `cv2_interpolate`: OpenCV interpolation
  - `lsb`: Latent Space upscaling

### `/scripts/` - Main Processing Scripts
- `extract.py`: Extract class - handles face detection & alignment
- `train.py`: Train class - handles model training
- `convert.py`: Convert class - handles face swapping
- `fsmedia.py`: Media handling (images/videos)
- `gui.py`: GUI launcher

### `/lib/gui/` - Desktop GUI (Tkinter)
- `command.py`: Command execution wrapper
- `options.py`: Options/settings panel
- `display_command.py`: Command display
- `display_graph.py`: Training graph visualization
- `popup_configure.py`: Configuration dialog
- `project.py`: Project management
- `theme.py`: Theme management

## 6. EXISTING APIS & WEB INTERFACES

### Current Status:
**NO existing web interface or REST API** - The application is:
- CLI-based with argument parsing
- GUI-based with Tkinter (desktop-only)
- Not designed for network access or API consumption

### What exists:
1. **Python-level API**: Direct class instantiation
   - `Extract(arguments)` → `process()`
   - `Train(arguments)` → `process()`
   - `Convert(arguments)` → `process()`

2. **Plugin System**: Extensible via plugin discovery
   - Custom detectors, aligners, models, trainers available as plugins

3. **Configuration System**: INI-based configs in `/config/`
   - Extract/Train/Convert have their own config sections
   - Plugin-specific defaults in `*_defaults.py` files

4. **Alignment Data Format**: JSON/binary serialization
   - Face positions, landmarks (68 points), masks stored per frame

## 7. CONFIGURATION & MODEL MANAGEMENT

### Configuration System (`lib/config.py`):
- **Framework**: Python's `configparser` (INI files)
- **Location**: `/config/` directory (auto-generated on first run)
- **Files**:
  - `extract.ini` - Extract plugin settings
  - `train.ini` - Train plugin settings
  - `convert.ini` - Convert plugin settings

### Config Structure:
```
[plugin_name]
option_1 = value1
option_2 = value2

# Options include:
# - min/max values for sliders
# - choices for dropdowns
# - fixed options (cannot change after model creation)
# - help text for UI tooltips
```

### Model Management:
- **Location**: User-specified models directory
- **Files Per Model**:
  - `model.h5` or `model.pkl` - Main model weights
  - `model.json` or `model_state.py` - Architecture/config
  - `*.bk` - Automatic backups (best iterations)
  - `state.pkl` - Training state

- **Features**:
  - Automatic backups when loss improves
  - Resume training from checkpoint
  - Multiple model variants support
  - Transfer learning support

### Training State:
- Model configuration (fixed)
- Current iteration count
- Loss history
- Optimizer state
- Learning rate schedule

## 8. TRAINING, CONVERSION & EXTRACTION WORKFLOWS

### Extract Workflow:

```
Input: Images/Video
    ↓
Load Input (single frame or video frame)
    ↓
Detector Plugin → Detects faces in frame
    ↓
Aligner Plugin → Aligns faces to landmarks
    ↓
Masker Plugins (multiple)
    ├── Components mask (eyes, nose, mouth)
    ├── Extended mask (face region)
    └── Custom masks (bisenet, unet, vgg, etc.)
    ↓
Optional Recognition Filter → Filter by face identity
    ↓
PNG Encoding → Save aligned faces as PNG + metadata
    ↓
Alignments JSON → Save frame metadata
    ↓
Output: Extracted faces PNG + alignments.json
```

**Key Classes**:
- `Extract`: Main orchestrator
- `Extractor`: Plugin coordination
- `ExtractMedia`: Frame data holder
- `DetectedFace`, `AlignedFace`: Face representations

### Train Workflow:

```
Input: Aligned face images (two directories)
    ↓
Load Images → PNG face images from extract stage
    ↓
Validate → Ensure faces have alignment metadata
    ↓
Model Initialization
    ├── Load existing model (if resuming)
    └── Create new model with selected architecture
    ↓
Trainer Plugin → Initialize training loop
    ↓
Training Loop (iterate until stopped)
    ├── Load batch of images
    ├── Forward pass → Model prediction
    ├── Calculate losses:
    │   ├── Perceptual loss
    │   ├── Feature loss
    │   ├── L1/L2 reconstruction loss
    │   └── Adversarial loss (if GAN)
    ├── Backward pass → Gradient computation
    ├── Optimizer step → Update weights
    ├── Save checkpoint (if improved)
    ├── Update preview (if enabled)
    └── Check for manual stop (keyboard interrupt)
    ↓
Output: Trained model in model directory
```

**Key Classes**:
- `Train`: Main orchestrator
- `ModelBase`: Base model class
- `TrainerBase`: Base trainer class
- `Preview`: Training visualization

### Convert Workflow:

```
Input: Source video/images + trained model
    ↓
Load Model → Load from trained model directory
    ↓
Load Source → Images or video frames
    ↓
Load Alignments → From alignments.json in source directory
    ↓
For Each Frame:
    ├── Load frame image
    ├── Detect faces (using extract plugins) OR load from alignments
    ├── Align faces to model input size
    ├── Model Inference → Get swapped faces
    ├── Scale output to original size
    ├── Apply mask blend
    ├── Apply color adjustment (histogram, seamless clone)
    ├── Blend with original face
    └── Save output frame
    ↓
Post-Process Output
    ├── Apply any final scaling/sharpening
    └── Encode to video (if video output)
    ↓
Output: Converted video/images with swapped faces
```

**Key Classes**:
- `Convert`: Main orchestrator
- `Converter`: Conversion coordination
- `Predict`: Model inference wrapper
- `DiskIO`: Frame I/O management

### Alignment Data Format:

**Stored in `.fsa` binary format (serialized JSON/pickle)**:

```json
{
  "frame_name.ext": {
    "faces": [
      {
        "x": 100,           // Bounding box left
        "y": 150,           // Bounding box top
        "w": 200,           // Bounding box width
        "h": 200,           // Bounding box height
        "landmarks_xy": [   // 68 facial landmarks
          [x1, y1], [x2, y2], ...
        ],
        "mask": {           // Optional masks
          "components": {...},
          "extended": {...}
        },
        "identity": {       // Optional face embeddings
          "vgg_face2": [...]
        }
      }
    ],
    "video_meta": {         // Video metadata
      "pts_time": 0.033,
      "keyframe": true
    }
  }
}
```

## 9. TECHNOLOGY STACK

### Core Technologies:
- **Python 3.10+** - Core language
- **TensorFlow 2.10.x** - Deep learning framework
- **Keras (TF Keras)** - High-level neural network API
- **NumPy** - Numerical computing
- **OpenCV** - Computer vision
- **Pillow** - Image processing
- **SciPy/scikit-learn** - Scientific computing

### Supporting Libraries:
- **tqdm** - Progress bars
- **FFmpeg/imageio** - Video processing
- **matplotlib** - Plotting
- **fastcluster** - Fast clustering
- **psutil** - System monitoring
- **Tkinter** - GUI (desktop)

### GPU Support:
- **NVIDIA CUDA/cuDNN** - GPU acceleration
- **AMD ROCm** - AMD GPU support
- **Apple Metal** - Apple Silicon support
- **DirectML** - Windows GPU support

### Multi-threading:
- Python **threading** - Thread pools
- Custom queue management
- Batch processing coordination

## 10. SYSTEM REQUIREMENTS

- **Python**: 3.10+ (64-bit required)
- **RAM**: 4GB minimum, 8GB+ recommended
- **VRAM**: 2GB minimum for GPU
- **GPU**: Optional but highly recommended (NVIDIA/AMD/Apple/DirectML)
- **Disk**: Model storage (100MB-1GB each)

## 11. DATA FLOW OVERVIEW

```
User Input
    ↓
CLI Arguments/GUI
    ↓
ScriptExecutor (launches appropriate script)
    ↓
Main Script (Extract/Train/Convert)
    ├── Load Configuration
    ├── Validate Arguments
    └── Initialize Plugins
    ↓
Plugin Pipeline
    ├── Load Models/Weights
    ├── Process Batches
    └── Coordinate Multi-threading
    ↓
Core Processing
    ├── Image I/O
    ├── Alignment Tracking
    ├── Model Inference/Training
    └── Post-processing
    ↓
Output
    ├── Images
    ├── Videos
    ├── Models
    └── Metadata (alignments)
```

## 12. KEY INSIGHTS FOR WEB INTERFACE DESIGN

### What Needs to Be Exposed:
1. **Process Management**
   - Start/stop/pause Extract, Train, Convert processes
   - Real-time progress tracking
   - Process status and logging

2. **Input/Output Management**
   - File upload/download
   - Video input handling
   - Batch processing

3. **Configuration**
   - Plugin selection (detector, aligner, model type, etc.)
   - Parameter tuning (via config system)
   - Model selection

4. **Model Management**
   - Model listing and upload
   - Training checkpoint management
   - Model metadata (configuration, training stats)

5. **Monitoring**
   - Training progress/loss graphs
   - GPU/CPU usage statistics
   - Alignment preview
   - Training preview images

6. **Utilities**
   - Alignment file management
   - Video frame extraction/assembly
   - Face filtering and sorting

### Challenges to Address:
1. **Long-running processes** - Extract, Train, Convert can take hours/days
2. **Large file sizes** - Videos can be GBs
3. **GPU resource sharing** - Limited GPU VRAM
4. **Multi-threading coordination** - Currently uses Python threading
5. **Stateful processing** - Models, alignments, configuration persist

### Opportunities:
1. Plugin architecture allows flexible input sources
2. Configuration system is extensible
3. Clear separation between CLI/GUI and processing logic
4. Model format is standardized
5. Alignment format is well-documented

