"""Celery tasks for FaceSwap operations."""
import sys
import os
from pathlib import Path
from typing import Dict, Any
from celery import Task
from datetime import datetime

from app.tasks.celery_app import celery_app
from app.core.config import settings

# Add faceswap to Python path
sys.path.insert(0, settings.FACESWAP_ROOT)


class CallbackTask(Task):
    """Base task with progress callback support."""

    def update_progress(self, progress: float, current_step: str = None):
        """Update task progress."""
        self.update_state(
            state="PROGRESS",
            meta={
                "progress": progress,
                "current_step": current_step,
                "timestamp": datetime.utcnow().isoformat(),
            },
        )


@celery_app.task(bind=True, base=CallbackTask, name="tasks.extract_faces")
def extract_faces(self, job_id: int, config: Dict[str, Any]) -> Dict[str, Any]:
    """
    Extract faces from images/video.

    Args:
        job_id: Job ID
        config: Extract configuration
            - input_dir: Input directory path
            - output_dir: Output directory path
            - detector: Face detector (s3fd, mtcnn, etc.)
            - aligner: Face aligner (fan, cv2-dnn, etc.)
            - masker: Face masker (optional)

    Returns:
        Result dictionary with status and output path
    """
    try:
        from scripts.extract import ExtractTrainingData
        from lib.utils import get_folder

        self.update_progress(0, "Initializing extraction")

        # Prepare arguments
        arguments = type("Arguments", (), {
            "input_dir": config["input_dir"],
            "output_dir": config["output_dir"],
            "detector": config.get("detector", "s3fd"),
            "aligner": config.get("aligner", "fan"),
            "masker": config.get("masker", None),
            "debug": False,
            "verbose": False,
            "skip_existing": False,
            "skip_faces": False,
            "extract_every_n": 1,
            "min_size": 0,
            "normalize_method": None,
            "re_feed": 0,
            "re_align": False,
            "save_interval": 0,
        })()

        self.update_progress(10, "Starting face extraction")

        # Run extraction
        extractor = ExtractTrainingData(
            input_location=arguments.input_dir,
            output_location=arguments.output_dir,
            arguments=arguments,
        )

        # Monkey-patch progress updates
        original_output = extractor._output_faces if hasattr(extractor, "_output_faces") else None

        def progress_callback(*args, **kwargs):
            # Approximate progress based on processed frames
            # Real implementation would need deeper integration
            self.update_progress(50, "Extracting faces")
            if original_output:
                return original_output(*args, **kwargs)

        if hasattr(extractor, "_output_faces"):
            extractor._output_faces = progress_callback

        # Process
        extractor.process()

        self.update_progress(100, "Extraction completed")

        return {
            "status": "success",
            "output_dir": config["output_dir"],
            "message": "Face extraction completed successfully",
        }

    except Exception as e:
        self.update_progress(0, f"Extraction failed: {str(e)}")
        return {
            "status": "error",
            "message": str(e),
        }


@celery_app.task(bind=True, base=CallbackTask, name="tasks.train_model")
def train_model(self, job_id: int, config: Dict[str, Any]) -> Dict[str, Any]:
    """
    Train a faceswap model.

    Args:
        job_id: Job ID
        config: Training configuration
            - model_dir: Model output directory
            - faces_a: Face A directory
            - faces_b: Face B directory
            - model: Model type
            - trainer: Trainer type
            - batch_size: Batch size
            - iterations: Number of iterations

    Returns:
        Result dictionary with status and model path
    """
    try:
        from scripts.train import Train
        from lib.training import TrainingDataGenerator

        self.update_progress(0, "Initializing training")

        # Prepare arguments
        arguments = type("Arguments", (), {
            "model_dir": config["model_dir"],
            "trainer": config.get("trainer", "original"),
            "batch_size": config.get("batch_size", 16),
            "iterations": config.get("iterations", 100000),
            "save_interval": config.get("save_interval", 1000),
            "preview": True,
            "write_image": False,
            "timelapse_input_a": None,
            "timelapse_input_b": None,
            "timelapse_output": None,
            "no_logs": False,
            "pingpong": True,
            "memory_saving_gradients": False,
            "optimizer_savings": False,
            "predict": False,
        })()

        # Set input directories
        arguments.input_a = config["faces_a"]
        arguments.input_b = config["faces_b"]

        self.update_progress(10, "Loading training data")

        # Initialize trainer
        trainer = Train(
            model_dir=arguments.model_dir,
            trainer_name=arguments.trainer,
            arguments=arguments,
        )

        self.update_progress(20, "Starting model training")

        # Train (this is a long-running operation)
        # In a real implementation, we'd need to integrate progress callbacks
        # from the training loop to update progress periodically
        trainer.process()

        self.update_progress(100, "Training completed")

        return {
            "status": "success",
            "model_dir": config["model_dir"],
            "message": "Model training completed successfully",
        }

    except Exception as e:
        self.update_progress(0, f"Training failed: {str(e)}")
        return {
            "status": "error",
            "message": str(e),
        }


@celery_app.task(bind=True, base=CallbackTask, name="tasks.convert_faces")
def convert_faces(self, job_id: int, config: Dict[str, Any]) -> Dict[str, Any]:
    """
    Convert faces in images/video using trained model.

    Args:
        job_id: Job ID
        config: Convert configuration
            - input_dir: Input directory
            - output_dir: Output directory
            - model_dir: Trained model directory
            - converter: Converter type
            - mask_type: Mask type

    Returns:
        Result dictionary with status and output path
    """
    try:
        from scripts.convert import Convert

        self.update_progress(0, "Initializing conversion")

        # Prepare arguments
        arguments = type("Arguments", (), {
            "input_dir": config["input_dir"],
            "output_dir": config["output_dir"],
            "model_dir": config["model_dir"],
            "converter": config.get("converter", "masked"),
            "mask_type": config.get("mask_type", "extended"),
            "blur_size": 2,
            "seamless_clone": False,
            "color_adjustment": "avg-color",
            "scaling": "none",
            "sharp_image": None,
            "draw_transparent": False,
            "writer": "opencv",
            "on_the_fly": False,
        })()

        self.update_progress(10, "Loading model")

        # Run conversion
        converter = Convert(
            output_folder=arguments.output_dir,
            arguments=arguments,
        )

        self.update_progress(20, "Starting face conversion")

        # Process
        converter.process()

        self.update_progress(100, "Conversion completed")

        return {
            "status": "success",
            "output_dir": config["output_dir"],
            "message": "Face conversion completed successfully",
        }

    except Exception as e:
        self.update_progress(0, f"Conversion failed: {str(e)}")
        return {
            "status": "error",
            "message": str(e),
        }
