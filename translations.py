# Simple translation dictionary (English <-> Hindi) used via session-based language switch
TRANSLATIONS = {
    'en': {
        'welcome': 'Welcome to Smart Panchayat',
        'login': 'Login',
        'register': 'Register',
        'logout': 'Logout',
        'rozgar': 'Rozgar',
        'my_documents': 'My Documents',
        'submit_complaint': 'Submit Complaint',
        'announcements': 'Announcements'
    },
    'hi': {
        'welcome': 'स्मार्ट पंचायत में आपका स्वागत है',
        'login': 'लॉगिन',
        'register': 'रजिस्टर',
        'logout': 'लॉगआउट',
        'rozgar': 'रोज़गार',
        'my_documents': 'मेरे दस्तावेज़',
        'submit_complaint': 'शिकायत दर्ज करें',
        'announcements': 'सूचनाएँ'
    }
}

def t(key, lang='en'):
    return TRANSLATIONS.get(lang, TRANSLATIONS['en']).get(key, key)
