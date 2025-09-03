# LLM Fine Tuning Project

A comprehensive project for fine-tuning Large Language Models (LLMs) with various techniques and optimizations.

## 🚀 Features

- **PDF Text Extraction**: Extract and preprocess text from PDF documents
- **Data Preprocessing**: Clean and format data for fine-tuning
- **Model Fine-tuning**: Support for various LLM architectures
- **Training Pipelines**: Optimized training workflows
- **Evaluation Tools**: Comprehensive model evaluation metrics
- **Model Export**: Export fine-tuned models in various formats

## 📁 Project Structure

```
LLM Fine Tuning/
├── data/                   # Data files and datasets
├── models/                 # Model files and checkpoints
├── src/                    # Source code
│   ├── data/              # Data processing modules
│   ├── models/            # Model definitions
│   ├── training/          # Training pipelines
│   ├── evaluation/        # Evaluation tools
│   └── utils/             # Utility functions
├── notebooks/              # Jupyter notebooks
├── configs/                # Configuration files
├── outputs/                # Training outputs and logs
├── tests/                  # Unit tests
├── requirements.txt        # Python dependencies
├── setup.py               # Package setup
└── README.md              # This file
```

## 🛠️ Installation

### Prerequisites

- Python 3.8+
- CUDA-compatible GPU (recommended for training)
- Git

### Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd "LLM Fine Tuning"
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv env
   source env/bin/activate  # On Windows: env\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Install the package in development mode**
   ```bash
   pip install -e .
   ```

## 📊 Usage

### PDF Text Extraction

```python
from src.data.pdf_extractor import PDFTextExtractor

extractor = PDFTextExtractor()
text = extractor.extract_text("path/to/document.pdf")
```

### Basic Fine-tuning

```python
from src.training.trainer import LLMTrainer

trainer = LLMTrainer(
    model_name="microsoft/DialoGPT-medium",
    dataset_path="path/to/dataset",
    output_dir="outputs/"
)

trainer.train()
```

## 🔧 Configuration

Create configuration files in the `configs/` directory to customize:

- Model parameters
- Training hyperparameters
- Data preprocessing settings
- Evaluation metrics

## 🧪 Testing

Run the test suite:

```bash
pytest tests/
```

## 📈 Training

### Quick Start

1. Prepare your dataset
2. Configure training parameters
3. Run training:

```bash
python -m src.training.train --config configs/training_config.yaml
```

### Monitoring

- Training logs are saved to `outputs/logs/`
- Use TensorBoard or Weights & Biases for visualization
- Checkpoints are saved automatically

## 📊 Evaluation

Evaluate your fine-tuned model:

```bash
python -m src.evaluation.evaluate --model_path outputs/checkpoint --test_data path/to/test_data
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Hugging Face for the transformers library
- PyTorch team for the deep learning framework
- The open-source community for various tools and libraries

## 📞 Support

If you encounter any issues or have questions:

- Open an issue on GitHub
- Check the documentation
- Review existing issues and discussions

## 🔄 Version History

- **v0.1.0** - Initial release with PDF extraction and basic fine-tuning
- **v0.2.0** - Added advanced training pipelines and evaluation tools
- **v0.3.0** - Enhanced data preprocessing and model export capabilities

---

**Note**: This project is actively maintained. Please check for updates regularly and report any bugs or feature requests.

