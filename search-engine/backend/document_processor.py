"""
Document Processor - Traitement et extraction de texte de différents formats
"""
import os
from typing import List, Dict, Any
import PyPDF2
import docx
from pathlib import Path


class DocumentProcessor:
    """Traite différents types de documents et extrait le texte"""
    
    SUPPORTED_FORMATS = ['.txt', '.pdf', '.docx', '.md']
    
    @staticmethod
    def process_file(file_path: str) -> Dict[str, Any]:
        """Traite un fichier et extrait son contenu"""
        file_path = Path(file_path)
        
        if not file_path.exists():
            return {
                "success": False,
                "error": f"Fichier non trouvé: {file_path}",
                "text": "",
                "metadata": {}
            }
        
        extension = file_path.suffix.lower()
        
        if extension not in DocumentProcessor.SUPPORTED_FORMATS:
            return {
                "success": False,
                "error": f"Format non supporté: {extension}",
                "text": "",
                "metadata": {}
            }
        
        try:
            if extension == '.txt' or extension == '.md':
                text = DocumentProcessor._process_text(file_path)
            elif extension == '.pdf':
                text = DocumentProcessor._process_pdf(file_path)
            elif extension == '.docx':
                text = DocumentProcessor._process_docx(file_path)
            else:
                return {
                    "success": False,
                    "error": f"Handler non implémenté pour: {extension}",
                    "text": "",
                    "metadata": {}
                }
            
            return {
                "success": True,
                "text": text,
                "metadata": {
                    "filename": file_path.name,
                    "format": extension,
                    "size": file_path.stat().st_size,
                    "path": str(file_path)
                }
            }
        
        except Exception as e:
            return {
                "success": False,
                "error": f"Erreur lors du traitement: {str(e)}",
                "text": "",
                "metadata": {}
            }
    
    @staticmethod
    def _process_text(file_path: Path) -> str:
        """Traite un fichier texte"""
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            return f.read()
    
    @staticmethod
    def _process_pdf(file_path: Path) -> str:
        """Traite un fichier PDF"""
        text_parts = []
        
        with open(file_path, 'rb') as f:
            pdf_reader = PyPDF2.PdfReader(f)
            
            for page_num in range(len(pdf_reader.pages)):
                page = pdf_reader.pages[page_num]
                text_parts.append(page.extract_text())
        
        return "\n\n".join(text_parts)
    
    @staticmethod
    def _process_docx(file_path: Path) -> str:
        """Traite un fichier DOCX"""
        doc = docx.Document(file_path)
        text_parts = []
        
        for paragraph in doc.paragraphs:
            if paragraph.text.strip():
                text_parts.append(paragraph.text)
        
        return "\n\n".join(text_parts)
    
    @staticmethod
    def chunk_text(text: str, chunk_size: int = 500, overlap: int = 50) -> List[str]:
        """Découpe le texte en chunks avec overlap pour la vectorisation"""
        if len(text) <= chunk_size:
            return [text]
        
        chunks = []
        start = 0
        
        while start < len(text):
            end = start + chunk_size
            chunk = text[start:end]
            
            # Essayer de couper à la fin d'une phrase
            if end < len(text):
                last_period = chunk.rfind('.')
                last_newline = chunk.rfind('\n')
                cut_point = max(last_period, last_newline)
                
                if cut_point > chunk_size * 0.5:  # Au moins 50% du chunk
                    chunk = chunk[:cut_point + 1]
                    end = start + cut_point + 1
            
            chunks.append(chunk.strip())
            start = end - overlap
        
        return chunks
    
    @staticmethod
    def process_directory(directory_path: str, recursive: bool = True) -> List[Dict[str, Any]]:
        """Traite tous les fichiers supportés dans un répertoire"""
        directory = Path(directory_path)
        results = []
        
        if not directory.exists() or not directory.is_dir():
            return results
        
        # Parcourir les fichiers
        pattern = '**/*' if recursive else '*'
        
        for file_path in directory.glob(pattern):
            if file_path.is_file() and file_path.suffix.lower() in DocumentProcessor.SUPPORTED_FORMATS:
                result = DocumentProcessor.process_file(str(file_path))
                results.append(result)
        
        return results
