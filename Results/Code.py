import speech_recognition as sr
import difflib

# Reference texts for accuracy comparison
reference_list = [
    "people use the internet to find information and gain knowledge",
    "speech recognition is a rapidly evolving field",
    "transportation systems are the future of transport",
    "communication is the key to success",
    "deep learning models require significant computational resources",
    "natural language processing enables machines to understand human language",
    "cybersecurity is important to protect data and privacy",
    "artificial intelligence is transforming various industries",
    "cloud computing offers process data and store information",
    "virtual reality and augmented reality are changing the way we interact with technology"
]

def recognize_speech(reference, recognizer, use_offline=False):
    with sr.Microphone() as source:
        print(f"Listening for: \"{reference}\"")
        audio = recognizer.listen(source)
        try:
            if use_offline:
                recognized = recognizer.recognize_sphinx(audio)
            else:
                recognized = recognizer.recognize_google(audio)
        except sr.UnknownValueError:
            recognized = "[Unrecognized]"
        return recognized

def calculate_accuracy(reference, recognized):
    matcher = difflib.SequenceMatcher(None, reference, recognized)
    return matcher.ratio() * 100

def main():
    recognizer = sr.Recognizer()
    recognized_texts = []
    total_accuracy = 0

    for reference in reference_list:
        recognized = recognize_speech(reference, recognizer, use_offline=False)
        recognized_texts.append(recognized)
        accuracy = calculate_accuracy(reference, recognized)
        total_accuracy += accuracy
        print(f"Recognized: \"{recognized}\"")
        print(f"Accuracy: {accuracy:.2f}%\n")

    average_accuracy = total_accuracy / len(reference_list)
    print(f"Overall Accuracy: {average_accuracy:.2f}%")

if __name__ == "__main__":
    main()
