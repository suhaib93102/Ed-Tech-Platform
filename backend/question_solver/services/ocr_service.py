"""
OCR Service - Handles text extraction from images with multi-language support
Supports Hindi, English, and other languages using Google Cloud Vision API
"""

import easyocr
import pytesseract
from PIL import Image
import numpy as np
import logging
import os
import json
from django.conf import settings

logger = logging.getLogger(__name__)


class OCRService:
    def __init__(self):
        """Initialize OCR service with Google Cloud Vision API primary, EasyOCR fallback"""
        self.google_vision_available = False
        self.easyocr_available = False
        
        # Try Google Cloud Vision first
        try:
            if settings.GOOGLE_VISION_API_KEY:
                import google.auth
                from google.oauth2 import service_account
                from google.cloud import vision
                
                # Parse the service account JSON
                service_account_info = json.loads(settings.GOOGLE_VISION_API_KEY)
                credentials = service_account.Credentials.from_service_account_info(service_account_info)
                
                self.vision_client = vision.ImageAnnotatorClient(credentials=credentials)
                self.google_vision_available = True
                logger.info("Google Cloud Vision API initialized successfully")
        except Exception as e:
            logger.warning(f"Failed to initialize Google Cloud Vision API: {e}")
        
        # Initialize EasyOCR as fallback
        try:
            if not self.google_vision_available:
                self.reader = easyocr.Reader(['en', 'hi'], gpu=False)
                self.easyocr_available = True
                logger.info("EasyOCR initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize EasyOCR: {e}")
        
        self.ocr_available = self.google_vision_available or self.easyocr_available
    
    def extract_text_from_image(self, image_path):
        """
        Extract text from image using Google Cloud Vision API (primary) or EasyOCR (fallback)
        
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
            # Try Google Cloud Vision first
            if self.google_vision_available:
                return self._extract_with_google_vision(image_path)
            
            # Fallback to EasyOCR
            if self.easyocr_available:
                return self._extract_with_easyocr(image_path)
            
            # Final fallback to Tesseract
            return self._fallback_tesseract(image_path)
            
        except Exception as e:
            logger.error(f"OCR extraction failed: {e}")
            return {
                'success': False,
                'error': str(e),
                'text': '',
                'confidence': 0
            }
    
    def _extract_with_google_vision(self, image_path):
        """Extract text using Google Cloud Vision API"""
        try:
            from google.cloud import vision
            
            # Read image file
            with open(image_path, 'rb') as image_file:
                content = image_file.read()
            
            image = vision.Image(content=content)
            
            # Perform text detection
            response = self.vision_client.text_detection(image=image)
            texts = response.text_annotations
            
            if not texts:
                logger.warning("No text detected by Google Cloud Vision")
                return self._extract_with_easyocr(image_path)
            
            # Extract the full text
            full_text = texts[0].description
            
            # Calculate confidence (Google Vision provides confidence per word)
            confidences = []
            for text in texts[1:]:  # Skip first annotation (full text)
                if hasattr(text, 'bounding_poly') and text.bounding_poly:
                    confidences.append(text.confidence or 0.8)  # Default confidence if not provided
            
            avg_confidence = sum(confidences) / len(confidences) if confidences else 0.8
            
            # Detect language
            language = self._detect_language_simple(full_text)
            
            return {
                'success': True,
                'text': full_text,
                'confidence': round(avg_confidence * 100, 2),
                'language': language,
                'method': 'google_vision'
            }
            
        except Exception as e:
            logger.error(f"Google Cloud Vision extraction failed: {e}")
            # Fallback to EasyOCR
            return self._extract_with_easyocr(image_path)
    
    def _extract_with_easyocr(self, image_path):
        """Extract text using EasyOCR"""
        try:
            if not self.easyocr_available:
                return self._fallback_tesseract(image_path)
            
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
                'method': 'easyocr'
            }
            
        except Exception as e:
            logger.error(f"EasyOCR extraction failed: {e}")
            return self._fallback_tesseract(image_path)
    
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
