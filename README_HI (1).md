# Inditube — Android + वीडियो सर्वर

## इस पैकेज में
- Android Studio प्रोजेक्ट
- FastAPI वीडियो बैकएंड
- फोन से वीडियो चुनकर सर्वर पर अपलोड करना
- अपलोड की गई वीडियो की सूची प्राप्त करना
- ऐप के अंदर ExoPlayer से वीडियो चलाना
- डाउनलोड endpoint
- 20 भाषा/Auto Mix voice UI विकल्प

## Backend चलाना
Docker और Docker Compose इंस्टॉल करें:
```bash
cd backend
docker compose up --build -d
```
जाँचें: `http://localhost:8000/health` और API docs: `http://localhost:8000/docs`.
वीडियो `backend/data` में सेव होंगी। Default upload limit 1 GiB है।

## Android Studio
`android/` फ़ोल्डर खोलें। `android/app/build.gradle.kts` में `API_BASE_URL` बदलें:
- Emulator पर कंप्यूटर का backend: `http://10.0.2.2:8000/`
- असली फोन पर उसी Wi-Fi के कंप्यूटर का LAN IP: `http://192.168.x.x:8000/`
- Internet deployment पर अपना HTTPS domain.
फिर Gradle Sync और Run करें।

## सीमाएँ / प्रोडक्शन से पहले
- इस पैकेज में AI dubbing engine लाइव नहीं है। ASR, translation, speaker diarization, TTS, audio alignment/mixing के लिए अलग worker और API credentials चाहिए। भाषा/voice विकल्प अभी UI हैं।
- YouTube या दूसरे प्लेटफॉर्म से हर वीडियो डाउनलोड करने का अधिकार/तकनीकी अनुमति नहीं होती। यह ऐप संरक्षित स्ट्रीम scrape या DRM bypass नहीं करता। YouTube और अन्य सेवाओं के लिए उनके अधिकृत SDK/API और नियम लागू होंगे।
- सार्वजनिक ऐप के लिए HTTPS, login/auth, upload quota, malware scanning, moderation, copyright reporting, cloud storage, CDN, backup और privacy policy जोड़ना जरूरी है।
- यह source package है, signed APK नहीं। इस चैट से कोई hosting account deploy नहीं हुआ।
