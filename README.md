---
title: Darija → Arabizi
emoji: 🎙️
colorFrom: red
colorTo: blue
sdk: static
app_file: index.html
short_description: Live Moroccan Darija speech to text in Arabizi, in your browser
---

# Darija → Arabizi

Live Moroccan Arabic speech recognition that writes in Arabizi (7, 9, 3, 2).

- One link, one button: press **Start mic**, allow microphone access, speak.
- Runs entirely in the browser with ONNX Runtime Web. Audio is never uploaded.
- Model: `darija-asr-host/wav2vec2-darija-arabizi-int8`, served from the Hugging Face CDN and cached by the browser (about 355 MB on first load).
- Committed lines are appended and never rewritten.

Edit `ARABIZI` in `index.html` to change the proposed Latin-letter mapping; the four digits come from the model's own vocabulary.
