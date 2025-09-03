# Getting Started with LLM Fine Tuning

This notebook demonstrates the basic usage of the LLM Fine Tuning package.

## Setup

First, let's install the required dependencies and import the necessary modules.

```python
# Install dependencies if not already installed
# !pip install -r ../requirements.txt

# Import required libraries
import sys
import os
sys.path.append('..')

try:
    from src.data.pdf_extractor import PDFTextExtractor
    print("✓ PDFTextExtractor imported successfully")
except ImportError as e:
    print(f"✗ Error importing PDFTextExtractor: {e}")
    print("Make sure to install the package first: pip install -e ..")
```

## PDF Text Extraction

Let's start by testing the PDF text extraction functionality.

```python
# Initialize the PDF extractor
extractor = PDFTextExtractor()
print("PDF extractor initialized successfully")
```

## Example Usage

Here's how you would use the extractor with a real PDF file:

```python
# Example usage (uncomment when you have a PDF file)
# pdf_path = "../data/sample.pdf"
# if os.path.exists(pdf_path):
#     text = extractor.extract_text(pdf_path)
#     print(f"Extracted text length: {len(text)} characters")
#     print(f"First 200 characters: {text[:200]}...")
# else:
#     print(f"PDF file not found at {pdf_path}")
#     print("Place a PDF file in the data/ directory to test extraction")
```

## Next Steps

1. **Prepare your data**: Place PDF files in the `data/` directory
2. **Configure training**: Modify `configs/default_config.yaml`
3. **Start training**: Use the training pipeline
4. **Evaluate results**: Use the evaluation tools

For more information, check the README.md file and other notebooks in this directory.

