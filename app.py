import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="Rural Thyroid Screening",
    page_icon="🩺",
    layout="centered"
)

# Load trained model
model = joblib.load("/content/thyroid_symptom_model.joblib")

# Translations
T = {
    "English": {
        "title": "Rural Thyroid Symptom Screening",
        "subtitle": "Answer the questions below",
        "language": "Choose your language",
        "age": "Age",
        "sex": "Sex",
        "female": "Female",
        "male": "Male",
        "yes": "Yes",
        "no": "No",
        "unknown": "Not sure",
        "weight": "Recent weight change",
        "gain": "Weight gain",
        "loss": "Weight loss",
        "stable": "No major change / Not sure",
        "hair": "Hair fall",
        "pain": "Body pains",
        "fatigue": "Fatigue or tiredness",
        "goitre": "Swelling in the neck",
        "pallor": "Pale skin",
        "oedema": "Swelling in feet or face",
        "acanthosis": "Dark, thick skin around neck",
        "surgery": "Previous neck or thyroid surgery",
        "radiation": "Previous radiation exposure to head or neck",
        "submit": "Check screening result",
        "result": "Screening result",
        "warning": "Important: This is an experimental screening tool, not a medical diagnosis. It cannot confirm or rule out thyroid disease. Please consult a qualified healthcare professional for medical evaluation. Do not start or change medicines based on this result.",
        "error": "Unable to calculate the result. Please check your answers."
    },
    "తెలుగు": {
        "title": "థైరాయిడ్ లక్షణాల ప్రాథమిక పరీక్ష",
        "subtitle": "క్రింది ప్రశ్నలకు సమాధానాలు ఇవ్వండి",
        "language": "మీ భాషను ఎంచుకోండి",
        "age": "వయస్సు",
        "sex": "లింగం",
        "female": "స్త్రీ",
        "male": "పురుషుడు",
        "yes": "అవును",
        "no": "కాదు",
        "unknown": "తెలియదు",
        "weight": "ఇటీవల బరువులో మార్పు",
        "gain": "బరువు పెరిగింది",
        "loss": "బరువు తగ్గింది",
        "stable": "మార్పు లేదు / తెలియదు",
        "hair": "జుట్టు రాలడం",
        "pain": "శరీర నొప్పులు",
        "fatigue": "అలసట",
        "goitre": "మెడ వాపు",
        "pallor": "చర్మం పాలిపోయినట్లు ఉండటం",
        "oedema": "కాళ్లు లేదా ముఖం వాపు",
        "acanthosis": "మెడ చుట్టూ చర్మం నల్లగా మందంగా ఉండటం",
        "surgery": "గతంలో మెడ లేదా థైరాయిడ్ శస్త్రచికిత్స",
        "radiation": "గతంలో తల లేదా మెడకు రేడియేషన్ చికిత్స",
        "submit": "పరీక్ష ఫలితాన్ని చూడండి",
        "result": "పరీక్ష ఫలితం",
        "warning": "ముఖ్యమైన సమాచారం: ఇది ప్రయోగాత్మక ప్రాథమిక పరీక్ష మాత్రమే; వైద్య నిర్ధారణ కాదు. ఇది థైరాయిడ్ వ్యాధిని నిర్ధారించదు లేదా పూర్తిగా లేదని చెప్పదు. వైద్య పరీక్ష కోసం అర్హత కలిగిన ఆరోగ్య నిపుణుడిని సంప్రదించండి. ఈ ఫలితం ఆధారంగా మందులు ప్రారంభించవద్దు లేదా మార్చవద్దు.",
        "error": "ఫలితాన్ని లెక్కించలేకపోయాము. మీ సమాధానాలను పరిశీలించండి."
    },
    "தமிழ்": {
        "title": "தைராய்டு அறிகுறிகள் ஆரம்ப பரிசோதனை",
        "subtitle": "கீழே உள்ள கேள்விகளுக்கு பதிலளிக்கவும்",
        "language": "உங்கள் மொழியைத் தேர்ந்தெடுக்கவும்",
        "age": "வயது",
        "sex": "பாலினம்",
        "female": "பெண்",
        "male": "ஆண்",
        "yes": "ஆம்",
        "no": "இல்லை",
        "unknown": "தெரியாது",
        "weight": "சமீபத்திய எடை மாற்றம்",
        "gain": "எடை அதிகரித்தது",
        "loss": "எடை குறைந்தது",
        "stable": "மாற்றம் இல்லை / தெரியாது",
        "hair": "முடி உதிர்தல்",
        "pain": "உடல் வலி",
        "fatigue": "சோர்வு",
        "goitre": "கழுத்து வீக்கம்",
        "pallor": "வெளிறிய தோல்",
        "oedema": "கால் அல்லது முக வீக்கம்",
        "acanthosis": "கழுத்தைச் சுற்றி கருமையான தடித்த தோல்",
        "surgery": "முன்பு கழுத்து அல்லது தைராய்டு அறுவை சிகிச்சை",
        "radiation": "முன்பு தலை அல்லது கழுத்துப் பகுதியில் கதிர்வீச்சு சிகிச்சை",
        "submit": "பரிசோதனை முடிவைப் பார்க்கவும்",
        "result": "பரிசோதனை முடிவு",
        "warning": "முக்கியம்: இது ஒரு பரிசோதனை முயற்சி மட்டுமே; மருத்துவ நோயறிதல் அல்ல. இது தைராய்டு நோயை உறுதிப்படுத்தவோ அல்லது இல்லை என்று நிராகரிக்கவோ முடியாது. மருத்துவ மதிப்பீட்டிற்கு தகுதியான சுகாதார நிபுணரை அணுகவும். இந்த முடிவின் அடிப்படையில் மருந்துகளைத் தொடங்கவோ மாற்றவோ வேண்டாம்.",
        "error": "முடிவைக் கணக்கிட முடியவில்லை. உங்கள் பதில்களைச் சரிபார்க்கவும்."
    },
    "മലയാളം": {
        "title": "തൈറോയ്ഡ് ലക്ഷണങ്ങളുടെ പ്രാഥമിക പരിശോധന",
        "subtitle": "താഴെയുള്ള ചോദ്യങ്ങൾക്ക് ഉത്തരം നൽകുക",
        "language": "നിങ്ങളുടെ ഭാഷ തിരഞ്ഞെടുക്കുക",
        "age": "പ്രായം",
        "sex": "ലിംഗം",
        "female": "സ്ത്രീ",
        "male": "പുരുഷൻ",
        "yes": "അതെ",
        "no": "അല്ല",
        "unknown": "അറിയില്ല",
        "weight": "അടുത്തകാലത്തെ ഭാരമാറ്റം",
        "gain": "ഭാരം കൂടി",
        "loss": "ഭാരം കുറഞ്ഞു",
        "stable": "മാറ്റമില്ല / അറിയില്ല",
        "hair": "മുടികൊഴിച്ചിൽ",
        "pain": "ശരീരവേദന",
        "fatigue": "ക്ഷീണം",
        "goitre": "കഴുത്തിലെ വീക്കം",
        "pallor": "ചർമ്മം വിളറിയതായി കാണപ്പെടുക",
        "oedema": "കാലിലോ മുഖത്തോ വീക്കം",
        "acanthosis": "കഴുത്തിന് ചുറ്റും കറുത്ത കട്ടിയുള്ള ചർമ്മം",
        "surgery": "മുമ്പ് കഴുത്തിലോ തൈറോയ്ഡിലോ ശസ്ത്രക്രിയ",
        "radiation": "മുമ്പ് തലയിലോ കഴുത്തിലോ റേഡിയേഷൻ ചികിത്സ",
        "submit": "പരിശോധനാ ഫലം കാണുക",
        "result": "പരിശോധനാ ഫലം",
        "warning": "പ്രധാനം: ഇത് പരീക്ഷണാടിസ്ഥാനത്തിലുള്ള പ്രാഥമിക പരിശോധന മാത്രമാണ്; മെഡിക്കൽ രോഗനിർണയമല്ല. തൈറോയ്ഡ് രോഗം സ്ഥിരീകരിക്കാനോ പൂർണ്ണമായി ഒഴിവാക്കാനോ ഇതിന് കഴിയില്ല. വൈദ്യപരിശോധനയ്ക്കായി യോഗ്യതയുള്ള ആരോഗ്യപ്രവർത്തകനെ സമീപിക്കുക. ഈ ഫലത്തിന്റെ അടിസ്ഥാനത്തിൽ മരുന്നുകൾ തുടങ്ങുകയോ മാറ്റുകയോ ചെയ്യരുത്.",
        "error": "ഫലം കണക്കാക്കാനായില്ല. നിങ്ങളുടെ ഉത്തരങ്ങൾ പരിശോധിക്കുക."
    },
    "हिन्दी": {
        "title": "थायरॉइड लक्षणों की प्रारंभिक जाँच",
        "subtitle": "नीचे दिए गए सवालों के जवाब दें",
        "language": "अपनी भाषा चुनें",
        "age": "उम्र",
        "sex": "लिंग",
        "female": "महिला",
        "male": "पुरुष",
        "yes": "हाँ",
        "no": "नहीं",
        "unknown": "पता नहीं",
        "weight": "हाल में वजन में बदलाव",
        "gain": "वजन बढ़ा",
        "loss": "वजन घटा",
        "stable": "कोई बड़ा बदलाव नहीं / पता नहीं",
        "hair": "बाल झड़ना",
        "pain": "शरीर में दर्द",
        "fatigue": "थकान",
        "goitre": "गर्दन में सूजन",
        "pallor": "त्वचा का पीला या फीका दिखना",
        "oedema": "पैरों या चेहरे पर सूजन",
        "acanthosis": "गर्दन के आसपास काली, मोटी त्वचा",
        "surgery": "पहले गर्दन या थायरॉइड की सर्जरी",
        "radiation": "पहले सिर या गर्दन पर रेडिएशन उपचार",
        "submit": "जाँच का परिणाम देखें",
        "result": "जाँच का परिणाम",
        "warning": "महत्वपूर्ण: यह केवल एक प्रयोगात्मक प्रारंभिक जाँच है, चिकित्सा निदान नहीं। यह थायरॉइड रोग की पुष्टि या उसे पूरी तरह खारिज नहीं कर सकती। चिकित्सा जाँच के लिए योग्य स्वास्थ्यकर्मी से सलाह लें। इस परिणाम के आधार पर दवा शुरू या बंद न करें।",
        "error": "परिणाम निकालना संभव नहीं हुआ। कृपया अपने जवाब जाँचें।"
    }
}

language = st.selectbox(
    "Language / భాష / மொழி / ഭാഷ / भाषा",
    list(T.keys())
)
t = T[language]

st.title("🩺 " + t["title"])
st.write(t["subtitle"])

yes_no = [t["no"], t["yes"]]

with st.form("thyroid_form"):
    age = st.number_input(t["age"], min_value=1, max_value=120, value=30)

    sex_label = st.radio(
        t["sex"],
        [t["female"], t["male"]],
        horizontal=True
    )

    weight_label = st.selectbox(
        t["weight"],
        [t["stable"], t["gain"], t["loss"]]
    )

    st.subheader(t["subtitle"])

    hair = st.radio(t["hair"], yes_no, horizontal=True)
    pain = st.radio(t["pain"], yes_no, horizontal=True)
    fatigue = st.radio(t["fatigue"], yes_no, horizontal=True)
    goitre = st.radio(t["goitre"], yes_no, horizontal=True)
    pallor = st.radio(t["pallor"], yes_no, horizontal=True)
    oedema = st.radio(t["oedema"], yes_no, horizontal=True)
    acanthosis = st.radio(t["acanthosis"], yes_no, horizontal=True)
    surgery = st.radio(t["surgery"], yes_no, horizontal=True)
    radiation = st.radio(t["radiation"], yes_no, horizontal=True)

    submitted = st.form_submit_button(t["submit"])

if submitted:
    try:
        test_data = {
            "age": int(age),
            "hair_fall": int(hair == t["yes"]),
            "body_pains": int(pain == t["yes"]),
            "fatigue": int(fatigue == t["yes"]),
            "goitre": int(goitre == t["yes"]),
            "pallor": int(pallor == t["yes"]),
            "oedema": int(oedema == t["yes"]),
            "acanthosis": int(acanthosis == t["yes"]),
            "neck_surgery_history": int(surgery == t["yes"]),
            "radiation_exposure": int(radiation == t["yes"]),
            "sex": "F" if sex_label == t["female"] else "M",
            "weight_change": (
                "Gain" if weight_label == t["gain"]
                else "Loss" if weight_label == t["loss"]
                else "Unknown"
            )
        }

        X = pd.DataFrame([test_data])
        X = X[list(model.feature_names_in_)]
        prediction = model.predict(X)[0]

        st.subheader(t["result"])
        st.success(str(prediction))
        st.warning(t["warning"])

    except Exception:
        st.error(t["error"])
        
