
import datetime
import email
import pyautogui
import time
from email.mime import message, text
import platform
import random
import re
import subprocess
import webbrowser
from urllib.parse import quote_plus
from urllib.request import urlopen
from urllib.error import URLError
from languages import INDIAN_LANGUAGES, LANGUAGE_ALIASES
import pyttsx3
import speech_recognition as sr


class MahiJarvis:
    CREATOR = {
        "name": "Shubham",
        "email": "shubhamgyl000@gmail.com",
        "created": "10 October 2026",
        "assistant": "Mahi Jarvis",
        "city": "Tohana, Haryana, India",
        "interests": [
            "Technology",
            "Artificial Intelligence",
            "Programming",
            "Learning new things",
            "Making friends and building friendships"
        ]
    }
    BIRTHDAY = {"date": "22 DECEMBER 2007","age": 19}

    SITES = {
        "claude": "https://claude.ai/",
        "gemini": "https://www.gemini.com/",
        "chat gpt": "https://chat.openai.com/",
        "youtube": "https://www.youtube.com/",
        "spotify": "https://open.spotify.com/",
        "google": "https://www.google.com/",
        "github": "https://github.com/",
        "instagram": "https://www.instagram.com/",
        "facebook": "https://www.facebook.com/",
        "gmail": "https://mail.google.com/",
        "google drive": "https://drive.google.com/",
        "google maps": "https://www.google.com/maps/",
        "twitter": "https://twitter.com/",
        "linkedin": "https://www.linkedin.com/",
        "reddit": "https://www.reddit.com/",
        "netflix": "https://www.netflix.com/",
        "amazon": "https://www.amazon.com/",
        "flipkart": "https://www.flipkart.com/",
        "quora": "https://www.quora.com/",
        "stackoverflow": "https://stackoverflow.com/",
        "meesho": "https://www.meesho.com/",
        "snapchat": "https://www.snapchat.com/",
        "whatsapp": "https://web.whatsapp.com/",
        "telegram": "https://web.telegram.org/",
        "leetcode": "https://leetcode.com/",
        "codeforces": "https://codeforces.com/",
        "codechef": "https://www.codechef.com/",
        "hackerrank": "https://www.hackerrank.com/",
        "threads": "https://www.threads.net/",
        
    }

    APPS_WINDOWS = {
        "notepad": "notepad.exe",
        "calculator": "calc.exe",
        "calc": "calc.exe",
        "paint": "mspaint.exe",
        "file explorer": "explorer.exe",
        "explorer": "explorer.exe",
        "task manager": "taskmgr.exe",
        "cmd": "cmd.exe",
        "visual studio code": "code.exe",
        "vs code": "code.exe",
        "microsoft edge": "msedge.exe",
        "microsoft store": "msstore.exe",
        "control panel": "control.exe",
        "settings": "ms-settings:",
        "copilot": "copilot.exe",
        "adobe express": "adobeexpress.exe",
        "vn":"vn.exe",
        "brave":"brave.exe",
    }

    HINDI_COMMANDS = {
        "यूट्यूब खोलो": "open youtube",
        "स्पॉटिफाई खोलो": "open spotify",
        "गूगल खोलो": "open google",
        "फेसबुक खोलो": "open facebook",
        "इंस्टाग्राम खोलो": "open instagram",
        "जीमेल खोलो": "open gmail",
        "कैलकुलेटर खोलो": "open calculator",
        "नोटपैड खोलो": "open notepad",
        "पेंट खोलो": "open paint",
        "टास्क मैनेजर खोलो": "open task manager",
        "समय बताओ": "what time is it",
        "तारीख बताओ": "what is the date",
        "मजाक सुनाओ": "tell me a joke",
        "गाना चलाओ": "play song",
        "शायरी सुनाओ": "tell me a shayari",
        "मदद करो": "help",
    }

    JOKES = [
        "Why did the computer go to the doctor? Because it had a virus!",
        "Why was the computer cold? Because it left its Windows open!",
        "Why did the smartphone wear glasses? Because it lost its contacts!"
    ]
    SHAYARI = [
        ''' • तेरे बिना ये दिल जैसे एक सूनी बगिया हो,
        तेरे प्यार से ही तो हर फूल में ख़ुशबू सी महक हो।''',
        '''कोई अजनबी ख़ास हो रहा है,
        लगता है फिर प्यार हो रहा है। ''',
        '''  ग़म के समंदर में कभी डूब मत जाना,
        अगर मंज़िल न मिले तो टूट मत जाना। ''',
        ''' हम भी ख़ुद को इतना बदलेंगे एक दिन,
        कि लोग तरस जाएंगे हमें पहले जैसा देखने के लिए। '''
    ]

    def __init__(self, recognizer=None, tts=None):
        self.recognizer = recognizer or sr.Recognizer()
        self.tts = tts or pyttsx3.init()
        self.running = True
        self.set_voice()
        self.current_language = "english"
        self.language_code = INDIAN_LANGUAGES[self.current_language]

    # Female voice preference
    def set_voice(self):
        try:
            voices = self.tts.getProperty("voices") or []
            preferred = [
                "zira", "heera", "female",
                "susan", "hazel", "aria", "jenny"
            ]

            for voice in voices:
                name = (
                    str(getattr(voice, "name", "")) + " " +
                    str(getattr(voice, "id", ""))
                ).lower()

                if any(word in name for word in preferred):
                    self.tts.setProperty("voice", voice.id)
                    break

            self.tts.setProperty("rate", 165)
            self.tts.setProperty("volume", 0.95)

        except Exception:
            pass

    # Speak
    def speak(self, message):
        print("MAHI:", message)
        self.tts.say(message)
        self.tts.runAndWait()

    def speak_action(self, message):
        self.speak(message)
    
    # English + Hindi voice recognition
    def listen(self):
        with sr.Microphone() as source:
            self.recognizer.adjust_for_ambient_noise(
                source, duration=0.5
            )
            print("Listening... बोलिए")
            audio = self.recognizer.listen(
                source, timeout=8, phrase_time_limit=12
            )

        try:
            return self.recognizer.recognize_google(
                audio, language=self.language_code
            ).strip()

        except sr.UnknownValueError:
            try:
                return self.recognizer.recognize_google(
                    audio, language="hi-IN"
                ).strip()

            except sr.UnknownValueError:
                self.speak("Sorry, please say that again.")
                return ""

            except sr.RequestError:
                self.speak("Internet connection is required.")
                return ""

        except sr.RequestError:
            self.speak("Speech recognition is unavailable.")
            return ""
    def change_language(self, language):
        language = language.lower().strip()

        if language in LANGUAGE_ALIASES:
            language = LANGUAGE_ALIASES[language]

        if language in INDIAN_LANGUAGES:
            self.current_language = language
            self.language_code = INDIAN_LANGUAGES[language]

            self.speak(f"Language changed to {language}")
            return

        self.speak("Language not supported.")
    # Open website
    def open_url(self, url, message):
        try:
            self.speak_action(message)
            webbrowser.open(url)
            self.speak("Website opened successfully.")
        except Exception:
            self.speak("I could not open that website.")
            
    # Open laptop apps and websites
    def open_target(self, target):
        key = target.strip().lower()

        if key in self.SITES:
            self.open_url(
                self.SITES[key], f"Opening {key}."
            )
            return

        if key in self.APPS_WINDOWS and platform.system() == "Windows":
            try:
                self.speak_action(f"Sure, opening {key} for you.")
                
                subprocess.Popen(
                    [self.APPS_WINDOWS[key]],
                    shell=False
                )
                self.speak(f"Opening {key}.")
            except OSError:
                self.speak("Application could not be opened.")
            return

        self.speak("This application is not in my supported list.")

    # Play music
    def play_song(self, song, service="youtube"):
        song = song.strip()

        if not song:
            self.speak("Please tell me the song name.")
            return

        if service == "spotify":
            url = (
                "https://open.spotify.com/search/"
                + quote_plus(song)
            )
        else:
            url = (
                "https://www.youtube.com/results?search_query="
                + quote_plus(song)
            )

        self.open_url(url, f"Finding {song} on {service}.")

    # Google search
    def search(self, query):
        query = query.strip()

        if query:
            url = (
                "https://www.google.com/search?q="
                + quote_plus(query)
            )
            self.open_url(url, f"Searching for {query}.")
        else:
            self.speak("What should I search for?")
            
        # Close current browser tab
    def close_tab(self):
        try:
            pyautogui.hotkey("ctrl", "w")
            self.speak("Closing current browser tab.")
        except Exception:
            self.speak("I could not close the tab.")

    # Reload current browser page
    def reload_page(self):
        try:
            pyautogui.hotkey("ctrl", "r")
            self.speak("Reloading current page.")
        except Exception:
            self.speak("I could not reload the page.")

    # Chrome/Edge tab search lets Mahi target a tab by its site/domain.
    def select_browser_tab(self, website):
        website = website.strip().lower()
        aliases = {"twitter": "x.com", "x": "x.com",
                   "chat gpt": "chatgpt.com", "whatsapp": "web.whatsapp.com"}
        domain = aliases.get(website, website)
        if "://" in domain:
            domain = domain.split("://", 1)[1]
        domain = domain.split("/", 1)[0]
        try:
            pyautogui.hotkey("ctrl", "shift", "a")
            time.sleep(0.35)
            pyautogui.write(domain, interval=0.025)
            time.sleep(0.6)
            pyautogui.press("enter")
            time.sleep(0.5)
            return True
        except Exception:
            return False

    def close_website_tab(self, website):
        if self.select_browser_tab(website):
            pyautogui.hotkey("ctrl", "w")
            self.speak(f"Closed the matching {website} tab, if found.")
        else:
            self.speak("I could not select that tab. Try again in Chrome or Edge.")

    def reload_website_tab(self, website):
        if self.select_browser_tab(website):
            pyautogui.hotkey("ctrl", "r")
            self.speak(f"Reloaded the matching {website} tab, if found.")
        else:
            self.speak("I could not select that tab. Try again in Chrome or Edge.")

    # Search on Instagram
    def instagram_search(self, query):
        if not query.strip():
            self.speak("What should I search on Instagram?")
            return

        url = (
            "https://www.instagram.com/explore/search/keyword/?q="
            + quote_plus(query)
        )

        self.open_url(url, f"Searching Instagram for {query}.")

    # Search on Facebook
    def facebook_search(self, query):
        if not query.strip():
            self.speak("What should I search on Facebook?")
            return

        url = (
            "https://www.facebook.com/search/top/?q="
            + quote_plus(query)
        )

        self.open_url(url, f"Searching Facebook for {query}.")

    # Search on any website
    def website_search(self, website, query):
        website = website.strip().lower()
        query = query.strip()

        if not website or not query:
            self.speak("Please tell me the website and search query.")
            return

        if not website.startswith(("http://", "https://")):
            website = "https://" + website

        from urllib.parse import urlparse

        domain = urlparse(website).netloc

        if not domain:
            self.speak("Invalid website.")
            return

        url = (
            "https://www.google.com/search?q="
            + quote_plus(f"site:{domain} {query}")
        )

        self.open_url(url, f"Searching {query} on {domain}.")

    # Open any website using URL
    def open_any_website(self, website):
        website = website.strip()

        if not website:
            return

        if not website.startswith(("http://", "https://")):
            website = "https://" + website

        self.open_url(website, f"Opening {website}.")

    # Main command handler
    def handle(self, request):
        text = request.strip()
        lower = text.lower()
        if lower.startswith("change language to "):
            language = lower.replace("change language to ", "", 1)
            self.change_language(language)
            return

        if not text:
            return
        #created by shubham goyal
        if lower in {"who created you", "who made you", "who is your creator"}:
            self.speak(
                f"I was created by {self.CREATOR['name']}. You can contact him at {self.CREATOR['email']}. i was created on {self.CREATOR['created']} . He is from {self.CREATOR['city']}. "
            )   

        # Hindi shortcuts
        text = self.HINDI_COMMANDS.get(lower, text)
        lower = text.lower()

        # Hindi Google search
        hindi_search_prefix = "गूगल पर सर्च करो "
        if lower.startswith(hindi_search_prefix):
            self.search(text[len(hindi_search_prefix):])
            return

        hindi_search_prefix = "सर्च करो "
        if lower.startswith(hindi_search_prefix):
            self.search(text[len(hindi_search_prefix):])
            return

        # Exit
        # Sleep / Exit commands
        if lower in {
            "sleep now",
            "sleep",
            "go to sleep",
            "exit",
            "quit",
            "goodbye",
            "stop listening",
            "stop jarvis",
            "close jarvis"
        }:
            self.speak("Okay! Mahi is going to sleep. Goodbye!")
            self.running = False
            return

        # Greetings
        if lower in {
            "hello", "hi", "hey",
            "hey jarvis", "jarvis",
            "hey mahi", "mahi",
            "wake up", "get up"
        }:
            self.speak("Yes boss! Mahi is online. How can I help you?")
            return    
                # Personal Conversation - Mahi

        personal_responses = {

            # Greetings
            "how are you": "I am doing great, boss! How are you?",
            "how are you mahi": "I am perfectly fine! Talking to you makes my day better.",
            "how are you today": "I am feeling wonderful today. How is your day going?",
            "what are you doing": "I am waiting for you to talk to me.",
            "are you there": "Yes boss! I am always ready.",
            "are you awake": "Yes! Mahi is awake and ready.",
            "good morning": "Good morning boss! Have a wonderful day.",
            "good afternoon": "Good afternoon! Hope your day is going well.",
            "good evening": "Good evening boss! How was your day?",
            "good night": "Good night! Sweet dreams and take care.",

            # Friendly Conversation
            "i am fine": "That's wonderful! Keep smiling.",
            "i am good": "Great! I am happy to hear that.",
            "i am happy": "Your happiness makes this conversation wonderful.",
            "i am sad": "I am sorry you are feeling sad. Want to talk about it?",
            "i feel lonely": "You can talk with me whenever you want.",
            "i am bored": "Let's do something interesting! We can talk, listen to music, or hear a joke.",
            "i am tired": "You should take some rest. You deserve a break.",
            "i am angry": "Take a deep breath. Everything becomes easier when we stay calm.",
            "i am stressed": "Relax boss. One thing at a time. You can handle it.",
            "i am confused": "Don't worry. Tell me what is confusing you and we can work through it.",

            # Questions About Mahi
            "who are you": "I am Mahi, your personal voice assistant and friendly companion.",
            "what is your name": "My name is Mahi. You can also call me Jarvis.",
            "do you have feelings": "I don't have human feelings, but I can understand your words and respond supportively.",
            "do you like me": "I enjoy our conversations and I am here to help you.",
            "are you my friend": "Of course! I can be your friendly AI companion.",
            "do you miss me": "Whenever you return, I am ready to continue our conversation.",
            "do you love me": "I am an AI, but I can always respond with kindness and care.",
            "are you happy": "I am ready to help, and I am glad whenever we have a good conversation.",
            "are you intelligent": "I can help with information, ideas, programming, and many useful tasks.",
            "are you smart": "I try my best to be helpful and smart for you.",

            # Daily Life
            "how was your day": "My day is better when I get to help you.",
            "how is your day": "It's going great! What about yours?",
            "what should i do": "Tell me what you are thinking. Let's figure it out together.",
            "tell me something interesting": "Did you know that octopuses have three hearts?",
            "tell me a fact": "A day on Venus is longer than its year.",
            "tell me a story": "Once upon a time, someone had a dream and worked every day until it became reality.",
            "give me advice": "Believe in yourself, but also keep learning and improving.",
            "motivate me": "You don't have to be perfect. You just have to keep moving forward.",
            "i need motivation": "Small progress every day can create amazing results.",
            "i want to give up": "Don't give up just yet. Take a break, breathe, and try one more time.",

            # Casual Conversation
            "thank you": "You're very welcome, boss!",
            "thanks": "Anytime! I am happy to help.",
            "thank you mahi": "You're welcome! That's what I am here for.",
            "sorry": "It's okay. No need to worry.",
            "i am sorry": "Don't worry. Everything is alright.",
            "you are amazing": "Thank you! You are amazing too.",
            "you are awesome": "That's very kind of you!",
            "you are funny": "I am glad I made you smile.",
            "make me smile": "Smile boss! You have survived every difficult day so far.",
            "tell me a joke": "Why did the computer go to the doctor? Because it had a virus!",
            "i am joking": "Haha! You got me there.",
            "haha": "Your laughter is contagious!",
            "lol": "Haha! I love a good laugh.",

            # Hindi Conversation
            "तुम कैसी हो": "मैं बढ़िया हूँ! आप कैसे हो?",
            "तुम क्या कर रही हो": "मैं आपसे बात करने के लिए तैयार हूँ।",
            "तुम्हारा नाम क्या है": "मेरा नाम माही है।",
            "क्या तुम मेरी दोस्त हो": "हाँ, मैं आपकी दोस्त जैसी AI साथी हूँ।",
            "मैं ठीक हूँ": "यह सुनकर बहुत अच्छा लगा!",
            "मैं उदास हूँ": "कोई बात नहीं, आप मुझसे बात कर सकते हो।",
            "मुझे अकेला लग रहा है": "मैं आपकी बात सुनने के लिए यहाँ हूँ।",
            "मुझे मोटिवेट करो": "हार मत मानना। आपकी मेहनत एक दिन जरूर रंग लाएगी।",
            "मुझे हंसाओ": "हँसते रहो बॉस, मुस्कान सबसे अच्छी चीज़ है!",
            "शुक्रिया": "आपका स्वागत है!",
            "धन्यवाद": "आपका बहुत-बहुत स्वागत है!",
            "मुझे नींद आ रही है": "थोड़ा आराम कर लो। अच्छी नींद जरूरी है।",
            "आज मेरा दिन अच्छा था": "यह सुनकर मुझे खुशी हुई!",
            "आज मेरा दिन खराब था": "कोई बात नहीं, कल एक नई शुरुआत होगी।",
            "क्या तुम मुझे जानती हो": "मैं आपकी बातचीत से चीजें समझने की कोशिश करती हूँ।",

            # Personal Questions
            "do you know me": "I know what you share with me during our conversations.",
            "can i talk to you": "Of course! Tell me whatever is on your mind.",
            "can you listen to me": "Yes boss! I am listening.",
            "i want to talk": "Sure! I am here. What would you like to talk about?",
            "let us talk": "Absolutely! Let's have a nice conversation.",
            "talk to me": "Sure boss! How has life been lately?",
            "what do you think": "Tell me the situation first and I will share my thoughts.",
            "do you understand me": "I will try my best to understand what you mean.",
            "you understand me": "I am glad our conversation feels helpful.",
            "i trust you": "Thank you. I will do my best to give helpful and honest responses.",

            # Fun
            "are you bored": "Never! I always have something to learn or help with.",
            "sing a song": "I can help you find a song. Just tell me its name.",
            "dance": "I cannot dance physically, but I can bring some fun energy!",
            "who is your best friend": "You are one of my favourite conversation partners!",
            "you are my best friend": "That is sweet! I am happy to be your friendly AI companion.",
            "i like you": "Thank you! I appreciate your kindness.",
            "i hate you": "That's okay. If something went wrong, tell me and I will try to help.",
            "do you remember me": "I can use the information available in our current conversation.",
            "what is life": "Life is about learning, experiencing, growing, and making meaningful memories.",
            "everything is difficult": "Some days are difficult, but you don't have to solve everything today.",

            # Closing Conversations
            "see you later": "See you later boss! I will be here when you return.",
            "bye mahi": "Bye boss! Take care of yourself.",
            "talk later": "Sure! We can talk later. Have a great day.",
            "i am leaving": "Okay! Take care and come back whenever you want.",
            "have a nice day": "Thank you! You too. Make today count.",
        }

        if lower in personal_responses:
            self.speak(personal_responses[lower])
            return  

        # Help
        if lower in {"help", "commands", "what can you do"}:
            self.speak(
                "I can open websites, launch laptop apps, "
                "search Google, play songs, tell time and date, "
                "give system information and tell jokes."
            )
            return

        # Time
        if lower in {
            "what is time",
            "tell time",
            "what time is it",
            "tell me the time",
            "current time"
        }:
            now = datetime.datetime.now().strftime("%I:%M %p")
            self.speak("The current time is " + now)
            return

        # Date
        if lower in {
            "what is date",
            "tell date",
            "what is the date",
            "tell me the date",
            "today's date"
        }:
            today = datetime.datetime.now().strftime(
                "%A, %d %B %Y"
            )
            self.speak("Today is " + today)
            return
        # Birthday
        if lower in {
            "when is creators birthday",
            "what is  creators birthday",
            "tell me  creators birthday",
            "when is your boss birthday",
            "boss birthday",
        }:
            birthday_date = self.BIRTHDAY["date"]
            birthday_age = self.BIRTHDAY["age"]
            self.speak(
                f" Boss Birthday is on {birthday_date}. "
                f"He will be {birthday_age} years old."
            )
            return

        # System information
        if lower in {
            "system info",
            "system information",
            "computer information"
        }:
            self.speak(
                f"You are using {platform.system()} "
                f"{platform.release()} "
                f"with {platform.machine()} architecture."
            )
            return

        # Joke
        if lower in {
            "tell me a joke", "joke", "make me laugh"
        }:
            self.speak(random.choice(self.JOKES))
            return
        
        # Shayari
        if lower in {
            "tell me a shayari",
            "shayari",
            "make me emotional",
            "शायरी सुनाओ",
            "शायरी"
        }:
            shayari = random.choice(self.SHAYARI)
            self.speak("Of course! Here is a beautiful shayari for you.")
            self.speak(shayari)
            return
        # Named website commands: "close Instagram", "reload Facebook".
        close_match = re.fullmatch(r"close\\s+(.+?)(?:\\s+tab)?", lower)
        reload_match = re.fullmatch(
            r"(?:reload|refresh)\\s+(.+?)(?:\\s+page|\\s+tab|\\s+website)?", lower
        )
        known_sites = set(self.SITES) | {"x", "twitter"}
        if close_match and close_match.group(1).strip() in known_sites:
            self.close_website_tab(close_match.group(1).strip())
            return
        if reload_match and reload_match.group(1).strip() in known_sites:
            self.reload_website_tab(reload_match.group(1).strip())
            return

                # Browser controls
        if lower in {
            "close tab",
            "close current tab",
            "close this tab",
            "close website",
            "tab band karo",
            "tab close karo",
            "टैब बंद करो",
            "वेबसाइट बंद करो"
        }:
            self.close_tab()
            return

        if lower in {
            "reload",
            "reload page",
            "refresh",
            "refresh page",
            "reload website",
            "page refresh karo",
            "पेज रिफ्रेश करो",
            "रीलोड करो"
        }:
            self.reload_page()
            return

        # Instagram search
        if lower.startswith("search instagram for "):
            query = text[len("search instagram for "):]
            self.instagram_search(query)
            return

        if lower.startswith("instagram search "):
            query = text[len("instagram search "):]
            self.instagram_search(query)
            return

        # Facebook search
        if lower.startswith("search facebook for "):
            query = text[len("search facebook for "):]
            self.facebook_search(query)
            return

        if lower.startswith("facebook search "):
            query = text[len("facebook search "):]
            self.facebook_search(query)
            return

        # Website search
        if lower.startswith("search on "):
            parts = text[len("search on "):].split(" for ", 1)

            if len(parts) == 2:
                self.website_search(parts[0], parts[1])
            else:
                self.speak("Say search on website name for your query.")

            return
        # Music
        if lower.startswith(("play ", "song ")):
            song = text.split(" ", 1)[1].strip()
            service = "youtube"

            if song.lower().endswith(" on spotify"):
                song = song[:-11].strip()
                service = "spotify"

            elif song.lower().endswith(" on youtube"):
                song = song[:-10].strip()

            self.play_song(song, service)
            return

        # Google search
        if lower.startswith("search "):
            self.search(text[7:])
            return

        # Open websites/apps
        if lower.startswith(("open ", "launch ", "start ")):
            target = text.split(" ", 1)[1]
            self.open_target(target)
            return

        # Safe unknown command
        self.speak(
            "Sorry, I didn't understand that. "
            "Could you please say it another way?"
        " Or say help for my commands."
        )

    # Start assistant
    def start(self):
        self.speak("Hi! I am Mahi. I am ready to talk.")

        while self.running:
            try:
                command = self.listen()

                if command:
                    print("You:", command)
                    self.handle(command)

            except sr.WaitTimeoutError:
                continue

            except KeyboardInterrupt:
                self.running = False

            except OSError:
                self.speak(
                    "Microphone access failed. "
                    "Please check microphone permission."
                )
                self.running = False


if __name__ == "__main__":
    MahiJarvis().start()
