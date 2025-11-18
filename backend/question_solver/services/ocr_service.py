"""
OCR Service - Handles text extraction from images with multi-language support
Supports Hindi, English, and other languages
"""

import easyocr
import pytesseract
from PIL import Image
import numpy as np
import logging
import os

logger = logging.getLogger(__name__)


class OCRService:
    def __init__(self):
        """Initialize OCR service with EasyOCR for multi-language support"""
        try:
            # Initialize EasyOCR with Hindi and English
            self.reader = easyocr.Reader(['en', 'hi'], gpu=False)
            self.ocr_available = True
            logger.info("EasyOCR initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize EasyOCR: {e}")
            self.ocr_available = False
    
    def extract_text_from_image(self, image_path):
        """
        Extract text from image using EasyOCR
        
        Args:
            image_path: Path to the image file
            
        Returns:
            dict: {
                'text': extracted text,
                'confidence': average confidence score,
                'language': detected language,
                'success': boolean
            }
        """
        try:
            if not self.ocr_available:
                return {
                    'success': False,
                    'error': 'OCR service not available',
                    'text': '',
                    'confidence': 0
                }
            
            # Read image using EasyOCR
            results = self.reader.readtext(image_path)
            
            if not results:
                # Fallback to Tesseract if EasyOCR fails
                return self._fallback_tesseract(image_path)
            
            # Extract text and confidence scores
            extracted_text = []
            confidences = []
            
            for (bbox, text, confidence) in results:
                extracted_text.append(text)
                confidences.append(confidence)
            
            # Combine all text
            full_text = ' '.join(extracted_text)
            avg_confidence = sum(confidences) / len(confidences) if confidences else 0
            
            # Detect language (simple heuristic)
            language = self._detect_language_simple(full_text)
            
            return {
                'success': True,
                'text': full_text,
                'confidence': round(avg_confidence * 100, 2),
                'language': language,
                'raw_results': results
            }
            
        except Exception as e:
            logger.error(f"OCR extraction failed: {e}")
            return {
                'success': False,
                'error': str(e),
                'text': '',
                'confidence': 0
            }
    
    def _fallback_tesseract(self, image_path):
        """Fallback to Tesseract OCR"""
        try:
            image = Image.open(image_path)
            text = pytesseract.image_to_string(image, lang='eng+hin')
            
            return {
                'success': True,
                'text': text,
                'confidence': 70,  # Estimated confidence
                'language': 'mixed',
                'method': 'tesseract'
            }
        except Exception as e:
            logger.error(f"Tesseract fallback failed: {e}")
            return {
                'success': False,
                'error': str(e),
                'text': '',
                'confidence': 0
            }
    
    def _detect_language_simple(self, text):
        """Simple language detection based on Unicode ranges"""
        if not text:
            return 'unknown'
        
        # Check for Devanagari script (Hindi)
        hindi_chars = sum(1 for char in text if '\u0900' <= char <= '\u097F')
        english_chars = sum(1 for char in text if char.isalpha() and ord(char) < 128)
        
        total_chars = hindi_chars + english_chars
        if total_chars == 0:
            return 'unknown'
        
        hindi_ratio = hindi_chars / total_chars
        
        if hindi_ratio > 0.5:
            return 'hindi'
        elif hindi_ratio > 0.1:
            return 'mixed'
        else:
            return 'english'
    
    def preprocess_image(self, image_path, output_path=None):
        """
        Preprocess image for better OCR accuracy
        - Convert to grayscale
        - Increase contrast
        - Denoise
        """
        try:
            image = Image.open(image_path)
            
            # Convert to grayscale
            if image.mode != 'L':
                image = image.convert('L')
            
            # Enhance contrast
            img_array = np.array(image)
            # Simple contrast enhancement
            img_array = np.clip((img_array - img_array.min()) * 255.0 / 
                               (img_array.max() - img_array.min()), 0, 255).astype(np.uint8)
            
            enhanced_image = Image.fromarray(img_array)
            
            if output_path:
                enhanced_image.save(output_path)
                return output_path
            
            return enhanced_image
            
        except Exception as e:
            logger.error(f"Image preprocessing failed: {e}")
            return image_path


# Global instance
ocr_service = OCRService()
