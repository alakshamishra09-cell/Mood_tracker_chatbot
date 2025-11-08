from transformers import pipeline

# Load a pre-trained emotion detection model
emotion_classifier = pipeline("text-classification", model="j-hartmann/emotion-english-distilroberta-base", return_all_scores=False)

def predict_mood(user_input):
    try:
        result = emotion_classifier(user_input)
        emotion = result[0]['label']
        return emotion
    except Exception as e:
        return "Error: " + str(e)
