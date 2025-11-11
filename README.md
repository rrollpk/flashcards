# Flashcard Generator - Generador de Flashcards con IA

Genera automáticamente flashcards de alta calidad desde tus notas de Obsidian usando IA (OpenAI o Anthropic).

## 🚀 Características

- ✨ Genera flashcards automáticamente desde archivos Markdown de Obsidian
- 🤖 Soporta OpenAI (GPT-4) y Anthropic (Claude)
- 📁 Procesa archivos individuales o carpetas completas
- 💾 Exporta en múltiples formatos: CSV, JSON, Anki
- 🎯 Crea preguntas que promueven la comprensión, no solo memorización

## 📦 Instalación

1. Clona o descarga este repositorio
2. Instala las dependencias:

```bash
pip install -r requirements.txt
```

## 🔑 Configuración

### Opción 1: Variable de entorno (recomendado)

**Para OpenAI:**
```bash
# Windows PowerShell
$env:OPENAI_API_KEY = "tu-api-key-aqui"

# Linux/Mac
export OPENAI_API_KEY="tu-api-key-aqui"
```

**Para Anthropic (Claude):**
```bash
# Windows PowerShell
$env:ANTHROPIC_API_KEY = "tu-api-key-aqui"

# Linux/Mac
export ANTHROPIC_API_KEY="tu-api-key-aqui"
```

### Opción 2: Parámetro en línea de comandos

Puedes pasar la API key directamente con `--api-key`

## 💻 Uso

### Procesar un archivo individual

```bash
python main.py "ruta/a/tu/nota.md"
```

### Procesar una carpeta completa

```bash
python main.py "ruta/a/tu/vault/carpeta"
```

### Especificar formato de salida

```bash
# CSV (por defecto)
python main.py "mi_nota.md" -f csv

# JSON
python main.py "mi_nota.md" -f json

# Anki (formato de importación)
python main.py "mi_nota.md" -f anki
```

### Usar Anthropic (Claude)

```bash
python main.py "mi_nota.md" --provider anthropic
```

### Especificar directorio de salida

```bash
python main.py "mi_nota.md" -o "mis_flashcards"
```

### Usar un modelo específico

```bash
# Con OpenAI
python main.py "mi_nota.md" --model gpt-4o

# Con Anthropic
python main.py "mi_nota.md" --provider anthropic --model claude-3-5-sonnet-20241022
```

## 📖 Ejemplos Completos

```bash
# Generar flashcards de toda una carpeta en formato CSV
python main.py "C:\Users\tu_usuario\Obsidian\Apuntes\Biologia" -o "flashcards_bio" -f csv

# Usar Claude con una nota específica
python main.py "nota_matematicas.md" --provider anthropic -f json

# Procesar con API key directa
python main.py "historia.md" --api-key "sk-..." -f anki
```

## 📝 Formatos de Salida

### CSV
Archivo CSV con columnas: `question`, `answer`, `source`, `created_at`
- Fácil de importar en Excel o Google Sheets
- Compatible con muchas aplicaciones de flashcards

### JSON
Archivo JSON estructurado con toda la información
- Útil para procesamiento posterior
- Incluye metadata completa

### Anki
Formato de texto separado por tabuladores
- Importable directamente en Anki
- Formato: `pregunta[TAB]respuesta`

## 🎓 Consejos de Uso

1. **Notas bien estructuradas**: Las notas con encabezados claros y buena organización generan mejores flashcards
2. **Conceptos clave**: Incluye definiciones, ejemplos y explicaciones en tus notas
3. **Revisión**: Revisa las flashcards generadas para asegurar calidad
4. **Batch processing**: Procesa carpetas completas para ahorrar tiempo

## 🔧 Opciones Avanzadas

```bash
python main.py --help
```

Muestra todas las opciones disponibles:
- `input_path`: Ruta a archivo o carpeta (requerido)
- `-o, --output`: Carpeta de salida (default: flashcards_output)
- `-f, --format`: Formato de salida (csv, json, anki)
- `--api-key`: API key del servicio de IA
- `--provider`: Proveedor de IA (openai, anthropic)
- `--model`: Modelo específico a usar

## 📄 Licencia

MIT License - Libre para uso personal y comercial

## 🤝 Contribuciones

¡Las contribuciones son bienvenidas! Siéntete libre de abrir issues o pull requests.

## ❓ Preguntas Frecuentes

**P: ¿Necesito una API key?**  
R: Sí, necesitas una API key de OpenAI o Anthropic.

**P: ¿Cuánto cuesta?**  
R: Depende del proveedor y modelo. GPT-4o-mini y Claude Haiku son opciones económicas.

**P: ¿Funciona con otros formatos además de Markdown?**  
R: Actualmente solo archivos .md, pero puedes modificar el código fácilmente.

**P: ¿Puedo personalizar el prompt?**  
R: Sí, edita el método `generate_flashcards_from_text` en `flashcard_generator.py`

## 🙏 Créditos

Creado con ❤️ para estudiantes que usan Obsidian
