"""Language data for Mahi/JARVIS (22 Indian languages).

Import INDIAN_LANGUAGES from this file in jarvis.py.
Speech recognition codes are provider-specific; Google Speech Recognition
may not support every code equally well.
"""

INDIAN_LANGUAGES = {
    "hindi": "hi-IN",
    "english": "en-IN",
    "bengali": "bn-IN",
    "telugu": "te-IN",
    "marathi": "mr-IN",
    "tamil": "ta-IN",
    "urdu": "ur-IN",
    "gujarati": "gu-IN",
    "kannada": "kn-IN",
    "odia": "or-IN",
    "malayalam": "ml-IN",
    "punjabi": "pa-IN",
    "assamese": "as-IN",
    "maithili": "mai-IN",
    "sanskrit": "sa-IN",
    "kashmiri": "ks-IN",
    "konkani": "kok-IN",
    "sindhi": "sd-IN",
    "dogri": "doi-IN",
    "manipuri": "mni-IN",
    "bodo": "brx-IN",
    "santhali": "sat-IN",
}

# Common spoken/recognized variants mapped to the dictionary keys above.
LANGUAGE_ALIASES = {
    "हिंदी": "hindi", "हिन्दी": "hindi",
    "english": "english", "अंग्रेजी": "english", "अंग्रेज़ी": "english",
    "বাংলা": "bengali", "bangla": "bengali",
    "తెలుగు": "telugu",
    "मराठी": "marathi",
    "தமிழ்": "tamil",
    "اردو": "urdu",
    "ગુજરાતી": "gujarati",
    "ಕನ್ನಡ": "kannada",
    "ଓଡ଼ିଆ": "odia",
    "മലയാളം": "malayalam",
    "ਪੰਜਾਬੀ": "punjabi",
    "অসমীয়া": "assamese",
    "मैथिली": "maithili",
    "संस्कृत": "sanskrit",
    "کٲشُر": "kashmiri",
    "कोंकणी": "konkani",
    "سنڌي": "sindhi",
    "डोगरी": "dogri",
    "মৈতৈলোন": "manipuri",
    "बड़ो": "bodo",
    "ᱥᱟᱱᱛᱟᱲᱤ": "santhali",
}
