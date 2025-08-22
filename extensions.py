# File upload handler
def handle_file_upload(file):
    content = file.read().decode("utf-8")
    return f"File uploaded successfully! ({len(content)} characters received)"

# Mood-based response
def mood_response(mood):
    moods = {
        "happy": "I'm glad you're feeling happy! 😊",
        "sad": "I'm here for you. 😔",
        "angry": "Take a deep breath. Let's talk it out. 😤",
    }
    return moods.get(mood.lower(), "Tell me more about your mood.")
