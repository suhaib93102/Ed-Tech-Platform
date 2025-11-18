"""
Main API Views for Question Solver
Implements the complete pipeline: OCR → Clean → Search → Scrape → Confidence → YouTube
"""

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser
from django.core.files.storage import default_storage
from django.core.files.base import ContentFile
import os
import logging

from .services import (
    ocr_service,
    text_processor,
    search_service,
    web_scraper,
    confidence_scorer,
    youtube_service
)

logger = logging.getLogger(__name__)


class QuestionSolverView(APIView):
    """
    Main API endpoint for question solving
    Accepts image upload or text input
    """
    parser_classes = [MultiPartParser, FormParser, JSONParser]
    
    def post(self, request):
        """
        Process question from image or text
        
        Request body:
        - image: Image file (for image upload)
        - text: Text query (for direct text input)
        - language: Optional language hint
        - max_results: Number of search results (default: 5)
        """
        try:
            # Check input type
            if 'image' in request.FILES:
                result = self._process_image(request)
            elif 'text' in request.data:
                result = self._process_text(request)
            else:
                return Response({
                    'error': 'Please provide either an image or text query'
                }, status=status.HTTP_400_BAD_REQUEST)
            
            return Response(result, status=status.HTTP_200_OK)
            
        except Exception as e:
            logger.error(f"Question solver error: {e}", exc_info=True)
            return Response({
                'error': 'Internal server error',
                'details': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    def _process_image(self, request):
        """
        Process image: OCR → Clean → Translate → Search → Results
        """
        image_file = request.FILES['image']
        max_results = int(request.data.get('max_results', 5))
        
        # Save image temporarily
        file_name = default_storage.save(f'temp/{image_file.name}', ContentFile(image_file.read()))
        file_path = default_storage.path(file_name)
        
        try:
            # Step 1: OCR - Extract text from image
            logger.info("Step 1: OCR extraction")
            ocr_result = ocr_service.extract_text_from_image(file_path)
            
            if not ocr_result['success']:
                return {
                    'error': 'OCR extraction failed',
                    'details': ocr_result.get('error', 'Unknown error')
                }
            
            extracted_text = ocr_result['text']
            ocr_confidence = ocr_result['confidence']
            
            # Step 2: Clean and normalize text
            logger.info("Step 2: Text cleaning")
            cleaned_text = text_processor.clean_text(extracted_text)
            
            # Step 3: Language detection and translation
            logger.info("Step 3: Language detection and translation")
            translation_result = text_processor.translate_to_english(cleaned_text)
            
            query_text = translation_result['translated']
            
            # Step 4: Generate search queries
            logger.info("Step 4: Generate search queries")
            search_queries = text_processor.generate_search_queries(query_text, max_queries=3)
            
            # Step 5: Search for solutions
            logger.info("Step 5: Web search")
            all_results = []
            for query in search_queries:
                search_result = search_service.search(query, count=max_results)
                if search_result['success']:
                    all_results.extend(search_result['results'])
            
            # Remove duplicates and filter by trust
            unique_results = self._deduplicate_results(all_results)
            filtered_results = search_service.filter_trusted_domains(unique_results)
            
            # Step 6: Fetch content from top URLs
            logger.info("Step 6: Fetch web content")
            top_urls = [r['url'] for r in filtered_results['results'][:5]]
            scraped_content = web_scraper.fetch_multiple_urls(top_urls, max_concurrent=3)
            
            # Step 7: Calculate confidence scores
            logger.info("Step 7: Calculate confidence")
            confidence_data = confidence_scorer.calculate_overall_confidence(
                ocr_confidence,
                filtered_results['results'],
                query_text
            )
            
            # Step 8: Get YouTube concept videos
            logger.info("Step 8: Fetch YouTube videos")
            youtube_results = youtube_service.search_concept_videos(query_text, max_results=3)
            
            # Cleanup temp file
            default_storage.delete(file_name)
            
            # Return complete results
            return {
                'success': True,
                'pipeline': 'image',
                'extracted_text': {
                    'original': extracted_text,
                    'cleaned': cleaned_text,
                    'translated': query_text if translation_result['translation_needed'] else None,
                    'language': ocr_result.get('language', 'unknown')
                },
                'ocr_confidence': ocr_confidence,
                'search_queries': search_queries,
                'search_results': {
                    'total': len(filtered_results['results']),
                    'trusted_count': filtered_results['trusted_count'],
                    'results': filtered_results['results'][:10]  # Top 10
                },
                'web_content': scraped_content,
                'confidence': confidence_data,
                'youtube_videos': youtube_results.get('videos', []),
                'metadata': {
                    'processing_steps': 8,
                    'image_processed': True,
                    'queries_generated': len(search_queries)
                }
            }
            
        finally:
            # Ensure cleanup
            if default_storage.exists(file_name):
                default_storage.delete(file_name)
    
    def _process_text(self, request):
        """
        Process direct text input: Clean → Translate → Search → Results
        """
        text_query = request.data['text']
        max_results = int(request.data.get('max_results', 5))
        
        # Step 1: Clean text
        logger.info("Step 1: Text cleaning")
        cleaned_text = text_processor.clean_text(text_query)
        
        # Step 2: Language detection and translation
        logger.info("Step 2: Language detection and translation")
        translation_result = text_processor.translate_to_english(cleaned_text)
        query_text = translation_result['translated']
        
        # Step 3: Generate search queries
        logger.info("Step 3: Generate search queries")
        search_queries = text_processor.generate_search_queries(query_text, max_queries=3)
        
        # Step 4: Search for solutions
        logger.info("Step 4: Web search")
        all_results = []
        for query in search_queries:
            search_result = search_service.search(query, count=max_results)
            if search_result['success']:
                all_results.extend(search_result['results'])
        
        # Remove duplicates and filter
        unique_results = self._deduplicate_results(all_results)
        filtered_results = search_service.filter_trusted_domains(unique_results)
        
        # Step 5: Fetch content from top URLs
        logger.info("Step 5: Fetch web content")
        top_urls = [r['url'] for r in filtered_results['results'][:5]]
        scraped_content = web_scraper.fetch_multiple_urls(top_urls, max_concurrent=3)
        
        # Step 6: Calculate confidence scores
        logger.info("Step 6: Calculate confidence")
        confidence_data = confidence_scorer.calculate_overall_confidence(
            100,  # Text input has 100% OCR confidence
            filtered_results['results'],
            query_text
        )
        
        # Step 7: Get YouTube concept videos
        logger.info("Step 7: Fetch YouTube videos")
        youtube_results = youtube_service.search_concept_videos(query_text, max_results=3)
        
        return {
            'success': True,
            'pipeline': 'text',
            'query': {
                'original': text_query,
                'cleaned': cleaned_text,
                'translated': query_text if translation_result['translation_needed'] else None,
                'language': translation_result['source_lang']
            },
            'search_queries': search_queries,
            'search_results': {
                'total': len(filtered_results['results']),
                'trusted_count': filtered_results['trusted_count'],
                'results': filtered_results['results'][:10]
            },
            'web_content': scraped_content,
            'confidence': confidence_data,
            'youtube_videos': youtube_results.get('videos', []),
            'metadata': {
                'processing_steps': 7,
                'image_processed': False,
                'queries_generated': len(search_queries)
            }
        }
    
    def _deduplicate_results(self, results):
        """
        Remove duplicate URLs from search results
        """
        seen_urls = set()
        unique_results = []
        
        for result in results:
            url = result.get('url', '')
            if url and url not in seen_urls:
                seen_urls.add(url)
                unique_results.append(result)
        
        return unique_results


class HealthCheckView(APIView):
    """
    Health check endpoint
    """
    def get(self, request):
        return Response({
            'status': 'healthy',
            'service': 'question-solver-api',
            'version': '1.0.0'
        })


class ServiceStatusView(APIView):
    """
    Check status of all integrated services
    """
    def get(self, request):
        from django.conf import settings
        
        status_data = {
            'ocr': {
                'available': ocr_service.ocr_available,
                'engine': 'EasyOCR' if ocr_service.ocr_available else 'unavailable'
            },
            'search': {
                'bing': bool(settings.BING_SEARCH_API_KEY),
                'serpapi': bool(settings.SERP_API_KEY)
            },
            'youtube': {
                'available': bool(settings.YOUTUBE_API_KEY)
            },
            'firecrawl': {
                'available': bool(settings.FIRECRAWL_API_KEY)
            }
        }
        
        return Response(status_data)
