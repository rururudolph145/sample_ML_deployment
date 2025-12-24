"""
Training script for disaster tweet classification model.

Based on the prototype notebook implementation.
"""
import os
import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")

import boto3
import evaluate
import numpy as np
import pandas as pd
import torch
from datasets import Dataset
from transformers import (
    AutoModelForSequenceClassification,
    AutoTokenizer,
    Trainer,
    TrainingArguments,
    pipeline
)

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from shared.config import (
    AWS_BUCKET_NAME,
    AWS_REGION,
    ID_TO_LABEL,
    LABEL_TO_ID,
    LOCAL_MODEL_PATH,
    MODEL_NAME,
    MODELS_DIR,
    S3_MODEL_PREFIX
)


def load_data():
    """Load and prepare the disaster tweets dataset."""
    print("Loading dataset...")
    df = pd.read_csv(
        'https://raw.githubusercontent.com/laxmimerit/All-CSV-ML-Data-Files-Download/'
        'refs/heads/master/twitter_disaster_tweets.csv',
        usecols=['text', 'target']
    )

    # Rename target to label
    df = df.rename(columns={'target': 'label'})

    print(f"Loaded {len(df)} samples")
    print(f"Dataset preview:\n{df.head()}")

    return df


def prepare_dataset(df):
    """Convert dataframe to HuggingFace dataset and split."""
    print("\nPreparing dataset...")

    dataset = Dataset.from_pandas(df)
    dataset = dataset.train_test_split(test_size=0.2, seed=42)

    print(f"Train samples: {len(dataset['train'])}")
    print(f"Test samples: {len(dataset['test'])}")

    return dataset


def tokenize_dataset(dataset):
    """Tokenize the dataset using TinyBERT tokenizer."""
    print("\nTokenizing dataset...")

    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    print(f"Using device: {device}")

    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME, use_fast=True)

    def tokenize_function(batch):
        return tokenizer(
            batch['text'],
            padding=True,
            truncation=True,
            max_length=100
        )

    # Apply tokenization
    dataset = dataset.map(
        tokenize_function,
        batched=True,
        batch_size=None
    )

    print("Tokenization complete")
    print(f"Features: {dataset['train'].features}")

    return dataset, tokenizer


def create_model():
    """Create the classification model."""
    print("\nCreating model...")

    model = AutoModelForSequenceClassification.from_pretrained(
        MODEL_NAME,
        num_labels=len(LABEL_TO_ID),
        id2label=ID_TO_LABEL,
        label2id=LABEL_TO_ID
    )

    print("Model created successfully")
    return model


def get_compute_metrics():
    """Create metrics computation function."""
    accuracy = evaluate.load("accuracy")

    def compute_metrics(eval_pred):
        logits, labels = eval_pred
        predictions = np.argmax(logits, axis=-1)
        return accuracy.compute(predictions=predictions, references=labels)

    return compute_metrics


def train_model(model, dataset, tokenizer):
    """Train the model."""
    print("\nSetting up training...")

    # Training arguments
    args = TrainingArguments(
        output_dir=MODELS_DIR,
        overwrite_output_dir=True,
        num_train_epochs=3,
        learning_rate=2e-5,
        per_device_train_batch_size=32,
        per_device_eval_batch_size=32,
        evaluation_strategy='epoch',
        save_strategy='epoch',
        logging_steps=50,
        load_best_model_at_end=True
    )

    # Create trainer
    trainer = Trainer(
        model=model,
        args=args,
        train_dataset=dataset['train'],
        eval_dataset=dataset['test'],
        compute_metrics=get_compute_metrics(),
        tokenizer=tokenizer
    )

    # Train
    print("\nStarting training...")
    trainer.train()

    # Evaluate
    print("\nEvaluating model...")
    eval_results = trainer.evaluate()
    print(f"Evaluation results: {eval_results}")

    return trainer


def save_model(trainer):
    """Save the trained model."""
    print(f"\nSaving model to {LOCAL_MODEL_PATH}...")

    LOCAL_MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    trainer.save_model(str(LOCAL_MODEL_PATH))

    print("Model saved successfully!")


def test_inference():
    """Test the saved model with inference."""
    print("\nTesting inference...")

    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    classifier = pipeline(
        'text-classification',
        model=str(LOCAL_MODEL_PATH),
        device=0 if device.type == 'cuda' else -1
    )

    test_data = [
        "I am so happy today!",
        "There is a flood in my area and I need help.",
        "There is a fire in the building!",
        "Beautiful weather today!"
    ]

    results = classifier(test_data)

    print("\nInference test results:")
    for text, result in zip(test_data, results):
        print(f"Text: {text}")
        print(f"  Label: {result['label']}, Score: {result['score']:.4f}")
        print()


def upload_directory(directory_path, bucket_name, s3_prefix, s3_client):
    """
    Upload directory to S3 with manifest file.

    Creates a manifest file for downloads without ListBucket permission.

    Args:
        directory_path: Local directory to upload
        bucket_name: S3 bucket name
        s3_prefix: S3 key prefix
        s3_client: Boto3 S3 client
    """
    uploaded_files = []

    for root, _, files in os.walk(directory_path):
        for file in files:
            file_path = os.path.join(root, file).replace("\\", "/")
            relpath = os.path.relpath(file_path, directory_path)
            s3_key = os.path.join(s3_prefix, relpath).replace("\\", "/")

            print(f"Uploading: {s3_key}")
            s3_client.upload_file(file_path, bucket_name, s3_key)

            # Store relative path for manifest
            uploaded_files.append(relpath.replace("\\", "/"))

    # Create and upload manifest file
    manifest_content = "\n".join(uploaded_files)
    manifest_local_path = "files.txt"

    with open(manifest_local_path, "w") as f:
        f.write(manifest_content)

    manifest_s3_key = f"{s3_prefix}/files.txt"
    print(f"\nUploading manifest: {manifest_s3_key}")
    s3_client.upload_file(manifest_local_path, bucket_name, manifest_s3_key)

    # Clean up local manifest
    os.remove(manifest_local_path)

    print(f"\nUpload complete! {len(uploaded_files)} files + manifest uploaded")


def main():
    """Main training pipeline."""
    print("=" * 50)
    print("Disaster Tweet Classification - Model Training")
    print("=" * 50)

    # Load data
    df = load_data()

    # Prepare dataset
    dataset = prepare_dataset(df)

    # Tokenize
    dataset, tokenizer = tokenize_dataset(dataset)

    # Create model
    model = create_model()

    # Train
    trainer = train_model(model, dataset, tokenizer)

    # Save
    save_model(trainer)

    # Test inference
    test_inference()

    print("\n" + "=" * 50)
    print("Training complete!")
    print("=" * 50)

    # Upload to S3
    s3_client = boto3.client('s3', region_name=AWS_REGION)
    upload_directory(LOCAL_MODEL_PATH, AWS_BUCKET_NAME, S3_MODEL_PREFIX, s3_client)


if __name__ == "__main__":
    main()
