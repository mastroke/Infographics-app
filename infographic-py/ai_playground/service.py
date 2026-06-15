"""AI service for Google AI (Gemini) integration."""
import os
import json
import re
from typing import Any, Dict, List, Optional
from .prompt import SYSTEM_PROMPT
from .types import AIModelConfig

try:
    import google.generativeai as genai
    GENAI_AVAILABLE = True
except ImportError:
    GENAI_AVAILABLE = False


def send_message(
    config: AIModelConfig,
    messages: List[Dict[str, str]]
) -> str:
    """Send message to AI and get response."""
    if not GENAI_AVAILABLE:
        raise ImportError("google-generativeai package is required. Install with: pip install google-generativeai")
    
    api_key = config.get('api_key') or os.environ.get('GOOGLE_CLOUD_API_KEY')
    if not api_key:
        raise ValueError("API key is required. Set GOOGLE_CLOUD_API_KEY environment variable or provide in config.")
    
    model_name = config.get('model', 'gemini-pro')
    use_vertex = config.get('vertex_ai', False)
    
    # Configure genai
    genai.configure(api_key=api_key)
    
    # Create model
    if use_vertex:
        # Use Vertex AI
        try:
            from google.cloud import aiplatform
            from vertexai.preview import generative_models
            
            # Initialize Vertex AI (requires project and location)
            project = os.environ.get('GOOGLE_CLOUD_PROJECT')
            location = os.environ.get('GOOGLE_CLOUD_LOCATION', 'us-central1')
            
            if project:
                aiplatform.init(project=project, location=location)
                model = generative_models.GenerativeModel(model_name)
            else:
                # Fallback to regular genai
                model = genai.GenerativeModel(model_name)
        except ImportError:
            # Fallback to regular genai if vertexai not available
            model = genai.GenerativeModel(model_name)
    else:
        model = genai.GenerativeModel(model_name)
    
    # Prepare messages with system prompt
    system_message = {'role': 'system', 'content': SYSTEM_PROMPT}
    all_messages = [system_message] + messages
    
    # Convert to genai format
    chat_messages = []
    for msg in all_messages:
        role = msg.get('role', 'user')
        content = msg.get('content', '')
        
        if role == 'system':
            # System message handling depends on API
            continue
        elif role == 'user':
            chat_messages.append({'role': 'user', 'parts': [content]})
        elif role == 'assistant':
            chat_messages.append({'role': 'model', 'parts': [content]})
    
    # Generate response
    try:
        if use_vertex and hasattr(model, 'start_chat'):
            chat = model.start_chat(history=chat_messages[:-1])
            response = chat.send_message(chat_messages[-1]['parts'][0])
            return response.text
        else:
            # Use generate_content with system instruction
            response = model.generate_content(
                SYSTEM_PROMPT + '\n\n' + '\n'.join([m['parts'][0] for m in chat_messages if m['role'] == 'user']),
                generation_config={
                    'temperature': 0.7,
                    'top_p': 0.95,
                    'top_k': 40,
                }
            )
            return response.text
    except Exception as e:
        raise RuntimeError(f"Failed to generate response: {str(e)}")


def generate_infographic(
    user_input: str,
    config: Optional[Dict[str, Any]] = None
) -> Dict[str, Any]:
    """Generate infographic configuration from user input."""
    config = config or {}
    
    api_key = config.get('api_key') or os.environ.get('GOOGLE_CLOUD_API_KEY')
    model = config.get('model', 'gemini-pro')
    vertex_ai = config.get('vertex_ai', False)
    
    ai_config: AIModelConfig = {
        'api_key': api_key,
        'model': model,
        'vertex_ai': vertex_ai,
    }
    
    messages = [
        {'role': 'user', 'content': user_input}
    ]
    
    response_text = send_message(ai_config, messages)
    
    # Parse JSON from response
    try:
        # Try to extract JSON from code blocks
        json_match = re.search(r'```(?:json)?\s*([\s\S]*?)```', response_text)
        if json_match:
            json_str = json_match.group(1)
        else:
            # Try to find JSON object in response
            json_match = re.search(r'\{[\s\S]*\}', response_text)
            if json_match:
                json_str = json_match.group(0)
            else:
                json_str = response_text
        
        parsed = json.loads(json_str)
        
        # Handle both {config: {...}} and direct config formats
        if isinstance(parsed, dict) and 'config' in parsed:
            return parsed['config']
        
        return parsed
    except json.JSONDecodeError as e:
        raise ValueError(f"Failed to parse AI response as JSON: {str(e)}\nResponse: {response_text}")

