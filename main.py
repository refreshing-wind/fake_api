import json
import time
import uuid
import os
import random
from datetime import datetime
from flask import Flask, request, Response, stream_with_context

app = Flask(__name__)

CALLED_DIR = "called"
os.makedirs(CALLED_DIR, exist_ok=True)

def log_request(data):
    """Logs the request data to a JSON file in the called directory."""
    # Format: yyyy-MM-dd hh:mm:ss_4digits
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    random_digits = random.randint(1000, 9999)
    filename = f"{timestamp}_{random_digits}.json"
    filepath = os.path.join(CALLED_DIR, filename)
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
    return filepath

@app.route("/v1/chat/completions", methods=["POST"])
def chat_completions():
    data = request.get_json()
    if not data:
        return {"error": "Invalid JSON"}, 400
    
    # Log the request
    log_request(data)
    
    stream = data.get("stream", False)
    model = data.get("model", "fake-model")
    messages = data.get("messages", [])
    
    # Simple fake response content
    content = "This is a fake response from the mock LLM API."
    
    if stream:
        def generate():
            # Simulate streaming
            chunk_id = f"chatcmpl-{uuid.uuid4()}"
            created = int(time.time())
            
            # Split content into words for simulation
            words = content.split()
            
            # Initial chunk
            yield f"data: {json.dumps({'id': chunk_id, 'object': 'chat.completion.chunk', 'created': created, 'model': model, 'choices': [{'index': 0, 'delta': {'role': 'assistant'}, 'finish_reason': None}]})}\n\n"
            
            for word in words:
                time.sleep(0.1) # Simulate delay
                chunk_data = {
                    "id": chunk_id,
                    "object": "chat.completion.chunk",
                    "created": created,
                    "model": model,
                    "choices": [{
                        "index": 0,
                        "delta": {"content": word + " "},
                        "finish_reason": None
                    }]
                }
                yield f"data: {json.dumps(chunk_data)}\n\n"
            
            # Final chunk
            yield f"data: {json.dumps({'id': chunk_id, 'object': 'chat.completion.chunk', 'created': created, 'model': model, 'choices': [{'index': 0, 'delta': {}, 'finish_reason': 'stop'}]})}\n\n"
            yield "data: [DONE]\n\n"

        return Response(stream_with_context(generate()), mimetype="text/event-stream")
    else:
        # Non-streaming response
        response_data = {
            "id": f"chatcmpl-{uuid.uuid4()}",
            "object": "chat.completion",
            "created": int(time.time()),
            "model": model,
            "choices": [{
                "index": 0,
                "message": {
                    "role": "assistant",
                    "content": content
                },
                "finish_reason": "stop"
            }],
            "usage": {
                "prompt_tokens": 10,
                "completion_tokens": 10,
                "total_tokens": 20
            }
        }
        return response_data

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)
