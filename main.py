#!/usr/bin/env python3
"""
Flashcard Generator - Genera flashcards desde notas de Obsidian usando IA
"""
import os
import sys
import argparse
from pathlib import Path
from flashcard_generator import FlashcardGenerator

# Cargar variables de entorno desde .env en la misma carpeta del script
env_path = Path(__file__).parent / '.env'
if env_path.exists():
    from dotenv import load_dotenv
    load_dotenv(env_path)


def main():
    parser = argparse.ArgumentParser(
        description='Genera flashcards desde tus notas de Obsidian usando IA'
    )
    parser.add_argument(
        'input_path',
        type=str,
        help='Ruta a la nota de Obsidian (.md) o carpeta con notas'
    )
    parser.add_argument(
        '-o', '--output',
        type=str,
        default='flashcards_output',
        help='Carpeta de salida para las flashcards (default: flashcards_output)'
    )
    parser.add_argument(
        '-f', '--format',
        type=str,
        choices=['anki', 'csv', 'json'],
        default='csv',
        help='Formato de salida (default: csv)'
    )
    parser.add_argument(
        '--api-key',
        type=str,
        help='API key para el servicio de IA (OpenAI o Anthropic)'
    )
    parser.add_argument(
        '--provider',
        type=str,
        choices=['openai', 'anthropic'],
        default='openai',
        help='Proveedor de IA (default: openai)'
    )
    parser.add_argument(
        '--model',
        type=str,
        help='Modelo específico a usar (ej: gpt-4, claude-3-sonnet)'
    )
    
    args = parser.parse_args()
    
    # Obtener API key desde argumentos o variable de entorno
    api_key = args.api_key
    if not api_key:
        env_var = 'OPENAI_API_KEY' if args.provider == 'openai' else 'ANTHROPIC_API_KEY'
        api_key = os.getenv(env_var)
        if not api_key:
            print(f"Error: API key no encontrada. Usa --api-key o establece {env_var}")
            sys.exit(1)
    
    # Verificar que el input existe
    input_path = Path(args.input_path)
    if not input_path.exists():
        print(f"Error: La ruta '{args.input_path}' no existe")
        sys.exit(1)
    
    # Crear generador de flashcards
    generator = FlashcardGenerator(
        api_key=api_key,
        provider=args.provider,
        model=args.model
    )
    
    # Procesar notas
    print(f"Procesando notas desde: {input_path}")
    try:
        flashcards = generator.generate_from_path(input_path)
        print(f"✓ Generadas {len(flashcards)} flashcards")
    except Exception as e:
        print(f"Error al generar flashcards: {e}")
        sys.exit(1)
    
    # Guardar resultados
    output_dir = Path(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    output_file = generator.save_flashcards(
        flashcards,
        output_dir,
        format=args.format
    )
    
    print(f"✓ Flashcards guardadas en: {output_file}")


if __name__ == '__main__':
    main()
