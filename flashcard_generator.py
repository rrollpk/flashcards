"""
Módulo principal para generar flashcards desde notas de Obsidian
"""
import os
import json
import csv
from pathlib import Path
from typing import List, Dict, Optional
from datetime import datetime


class FlashcardGenerator:
    """Genera flashcards desde notas de Obsidian usando IA"""
    
    def __init__(self, api_key: str, provider: str = 'openai', model: Optional[str] = None):
        """
        Inicializa el generador de flashcards
        
        Args:
            api_key: API key del proveedor de IA
            provider: 'openai' o 'anthropic'
            model: Modelo específico a usar (opcional)
        """
        self.api_key = api_key
        self.provider = provider.lower()
        
        # Configurar cliente según proveedor
        if self.provider == 'openai':
            try:
                from openai import OpenAI
                self.client = OpenAI(api_key=api_key)
                self.model = model or 'gpt-4o-mini'
            except ImportError:
                raise ImportError("Instala openai: pip install openai")
                
        elif self.provider == 'anthropic':
            try:
                from anthropic import Anthropic
                self.client = Anthropic(api_key=api_key)
                self.model = model or 'claude-3-5-sonnet-20241022'
            except ImportError:
                raise ImportError("Instala anthropic: pip install anthropic")
        else:
            raise ValueError(f"Proveedor no soportado: {provider}")
    
    def read_obsidian_note(self, file_path: Path) -> str:
        """Lee una nota de Obsidian y devuelve su contenido"""
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    
    def generate_flashcards_from_text(self, text: str, source_file: str = "") -> List[Dict]:
        """
        Genera flashcards desde un texto usando IA
        
        Args:
            text: Contenido de la nota
            source_file: Nombre del archivo fuente
            
        Returns:
            Lista de flashcards en formato dict
        """
        prompt = f"""Analyze the following study note text and generate high-quality flashcards IN ENGLISH.

TEXT:
{text}

INSTRUCTIONS:
- Generate between 5 and 15 flashcards depending on the amount of information
- Each flashcard must have a clear question and a concise answer
- Focus on key concepts, definitions, processes, and important relationships
- Questions should promote understanding, not just memorization
- If there are examples, create questions that use them
- Keep answers precise but complete
- ALL questions and answers must be in ENGLISH, even if the source text is in another language

OUTPUT FORMAT (JSON):
Respond ONLY with a valid JSON array, without additional text:
[
  {{
    "question": "Question here?",
    "answer": "Answer here"
  }},
  ...
]
"""
        
        if self.provider == 'openai':
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are an expert at creating high-quality educational flashcards. You respond only in JSON format. Always generate questions and answers in English, regardless of the source language."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                response_format={"type": "json_object"}
            )
            content = response.choices[0].message.content
            
        else:  # anthropic
            response = self.client.messages.create(
                model=self.model,
                max_tokens=4096,
                messages=[
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7
            )
            content = response.content[0].text
        
        # Parsear respuesta JSON
        try:
            # Intentar extraer JSON si hay texto adicional
            if '[' in content:
                start = content.index('[')
                end = content.rindex(']') + 1
                content = content[start:end]
            
            result = json.loads(content)
            
            # Si el resultado es un objeto con clave que contiene el array
            if isinstance(result, dict):
                # Buscar el array de flashcards
                for key, value in result.items():
                    if isinstance(value, list):
                        result = value
                        break
            
            # Agregar metadata
            for card in result:
                card['source'] = source_file
                card['created_at'] = datetime.now().isoformat()
            
            return result
            
        except json.JSONDecodeError as e:
            print(f"Error al parsear JSON: {e}")
            print(f"Respuesta: {content[:200]}...")
            return []
    
    def generate_from_path(self, path: Path) -> List[Dict]:
        """
        Genera flashcards desde un archivo o carpeta
        
        Args:
            path: Ruta a archivo .md o carpeta con archivos .md
            
        Returns:
            Lista de todas las flashcards generadas
        """
        all_flashcards = []
        
        if path.is_file():
            if path.suffix == '.md':
                print(f"  Procesando: {path.name}")
                content = self.read_obsidian_note(path)
                flashcards = self.generate_flashcards_from_text(content, path.name)
                all_flashcards.extend(flashcards)
        
        elif path.is_dir():
            # Procesar todos los archivos .md en la carpeta
            md_files = list(path.rglob('*.md'))
            print(f"Encontrados {len(md_files)} archivos .md")
            
            for md_file in md_files:
                print(f"  Procesando: {md_file.relative_to(path)}")
                content = self.read_obsidian_note(md_file)
                flashcards = self.generate_flashcards_from_text(content, str(md_file.relative_to(path)))
                all_flashcards.extend(flashcards)
        
        return all_flashcards
    
    def save_flashcards(self, flashcards: List[Dict], output_dir: Path, format: str = 'csv') -> Path:
        """
        Guarda las flashcards en el formato especificado
        
        Args:
            flashcards: Lista de flashcards
            output_dir: Directorio de salida
            format: 'csv', 'json' o 'anki'
            
        Returns:
            Path al archivo generado
        """
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        
        if format == 'json':
            output_file = output_dir / f'flashcards_{timestamp}.json'
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(flashcards, f, ensure_ascii=False, indent=2)
        
        elif format == 'csv':
            output_file = output_dir / f'flashcards_{timestamp}.csv'
            with open(output_file, 'w', encoding='utf-8', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=['question', 'answer', 'source', 'created_at'])
                writer.writeheader()
                writer.writerows(flashcards)
        
        elif format == 'anki':
            # Formato para importar en Anki (separado por tabuladores)
            output_file = output_dir / f'flashcards_{timestamp}.txt'
            with open(output_file, 'w', encoding='utf-8') as f:
                for card in flashcards:
                    f.write(f"{card['question']}\t{card['answer']}\n")
        
        return output_file
