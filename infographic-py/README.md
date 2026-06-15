# Infographic Python

A Python port of the AntV Infographic library - an infographic generation and rendering framework.

## Features

- 📦 **Ready to use**: Built-in templates, data-item components, and layouts
- 🎨 **Themeable**: Hand-drawn (rough), gradients, patterns, multiple presets
- 🧩 **Composable**: Structures, items, and render units are fully componentized
- 🎯 **Declarative Configuration**: Simple and clear configuration approach
- 🤖 **AI-friendly**: Works with Google AI (Gemini) for text-to-infographic generation

## Installation

```bash
pip install -r requirements.txt
```

## Quick Start

```python
from infographic import Infographic

infographic = Infographic({
    'template': 'list-row-simple-horizontal-arrow',
    'data': {
        'items': [
            {'label': 'Step 1', 'desc': 'Start'},
            {'label': 'Step 2', 'desc': 'In Progress'},
            {'label': 'Step 3', 'desc': 'Complete'},
        ],
    },
})

svg_string = infographic.render()
print(svg_string)
```

## AI Playground

Run the web playground:

```bash
cd playground
python app.py
```

Then open http://localhost:5000 in your browser.

Set the `GOOGLE_CLOUD_API_KEY` environment variable or provide it in the UI.

## Usage with Google AI

```python
from ai_playground import generate_infographic

config = generate_infographic(
    "Product lifecycle from introduction to growth phase",
    config={
        'api_key': 'your-api-key',
        'model': 'gemini-pro',
        'vertex_ai': True,  # Use Vertex AI
    }
)

infographic = Infographic(config)
svg = infographic.render()
```

## Project Structure

- `infographic/` - Core library
- `ai_playground/` - AI integration with Google AI
- `playground/` - Web interface

## Status

This is a work-in-progress port. Core infrastructure is in place:
- ✅ Type system
- ✅ SVG builder
- ✅ Theme system
- ✅ Template registry
- ✅ Options parser
- ✅ AI service (Google AI)
- ✅ Web playground
- ⏳ Structure components (39 types - pending)
- ⏳ Item components (30 types - pending)
- ⏳ Renderer system (pending)
- ⏳ Full template set (100+ templates - partial)

## License

MIT

