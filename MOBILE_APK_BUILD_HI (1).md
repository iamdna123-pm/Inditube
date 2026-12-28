# मोबाइल से Inditube APK बनाना

इस ZIP में GitHub Actions workflow जोड़ा गया है। यह Android debug APK बनाकर GitHub Actions artifact में रखेगा। यह APK अभी इस चैट में compile नहीं हुआ है।

## मोबाइल से build करने के चरण
1. GitHub पर account बनाएं या sign in करें।
2. नया repository बनाएं, नाम `Inditube` रखें।
3. इस ZIP को फोन में extract करें।
4. Extract किए गए सभी files/folders repository में upload करें। `.github/workflows/build-apk.yml` सहित hidden `.github` folder भी upload होना जरूरी है।
5. GitHub repository में Actions tab खोलें।
6. `Build Inditube Android APK` workflow चुनकर `Run workflow` दबाएं।
7. Build सफल होने पर workflow run खोलें। नीचे Artifacts में `Inditube-debug-apk` डाउनलोड करें।
8. ZIP artifact को फोन में extract करें। `app-debug.apk` पर tap करके install करें। Android पूछे तो उस source से install की अनुमति दें।

## महत्वपूर्ण
- यह debug APK होगा, Play Store release/signing APK नहीं।
- पहली बार build fail हो तो Actions के error logs देखने होंगे।
- APK में API_BASE_URL फिलहाल Android emulator के लिए `http://10.0.2.2:8000/` है। असली फोन में वीडियो upload/play करने के लिए deployed HTTPS backend URL लगाना जरूरी है।
- AI dubbing backend अभी शामिल/चालू नहीं है; इस build में dubbing controls केवल UI हैं।
