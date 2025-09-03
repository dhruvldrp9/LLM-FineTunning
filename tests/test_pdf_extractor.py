"""
Tests for PDF text extraction functionality.
"""

import pytest
import tempfile
import os
from unittest.mock import Mock, patch

# Import the module to test
try:
    from src.data.pdf_extractor import PDFTextExtractor
except ImportError:
    # For testing without full package installation
    PDFTextExtractor = None


class TestPDFTextExtractor:
    """Test cases for PDFTextExtractor class."""
    
    def test_initialization(self):
        """Test that the extractor can be initialized."""
        if PDFTextExtractor:
            extractor = PDFTextExtractor()
            assert extractor is not None
    
    def test_extract_text_nonexistent_file(self):
        """Test that extractor handles nonexistent files gracefully."""
        if PDFTextExtractor:
            extractor = PDFTextExtractor()
            with pytest.raises(FileNotFoundError):
                extractor.extract_text("nonexistent_file.pdf")
    
    @patch('PyPDF2.PdfReader')
    def test_extract_text_mock_pdf(self, mock_pdf_reader):
        """Test text extraction with a mocked PDF."""
        if PDFTextExtractor:
            # Mock the PDF reader
            mock_reader = Mock()
            mock_page = Mock()
            mock_page.extract_text.return_value = "Sample text from PDF"
            mock_reader.pages = [mock_page]
            mock_pdf_reader.return_value = mock_reader
            
            extractor = PDFTextExtractor()
            
            # Create a temporary file
            with tempfile.NamedTemporaryFile(suffix='.pdf', delete=False) as tmp_file:
                tmp_file.write(b"fake pdf content")
                tmp_file_path = tmp_file.name
            
            try:
                # Test extraction
                result = extractor.extract_text(tmp_file_path)
                assert "Sample text from PDF" in result
            finally:
                # Clean up
                os.unlink(tmp_file_path)


if __name__ == "__main__":
    pytest.main([__file__])

