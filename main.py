from transformers import pipeline

summarizer = pipeline("summarization", model="sshleifer/distilbart-cnn-12-6")

text = """Artificial Intelligence is changing the world. It helps students to learn faster, doctors to find diseases early, and farmers to predict weather. In colleges, AI is used for attendance, notes making and exam preparation. In future, every job will use AI in some way."""

result = summarizer(text, max_length=40, min_length=10, do_sample=False)
print("SUMMARY:")
print(result[0]['summary_text'])
