import tkinter as tk
from tkinter import ttk
languages =['igala','hausa','igbo','yoruba','benin']

translations = {
    "come": {
        "igala": {"word": "lowa", "pronunciation": "loh-wah"},
        "hausa": {"word": "zo", "pronunciation": "zoh"},
        "igbo": {"word": "bia", "pronunciation": "bee-ah"},
        "yoruba": {"word": "wa", "pronunciation": "wah"},
        "benin": {"word": "lare", "pronunciation": "lah-reh"},
    },
    "go": {
        "igala": {"word": "lo", "pronunciation": "loh"},
        "hausa": {"word": "tafi", "pronunciation": "tah-fee"},
        "igbo": {"word": "gaa", "pronunciation": "gah"},
        "yoruba": {"word": "lo", "pronunciation": "loh"},
        "benin": {"word": "yo", "pronunciation": "yoh"},
    },
    "eat": {
        "igala": {"word": "je", "pronunciation": "jeh"},
        "hausa": {"word": "ci", "pronunciation": "chee"},
        "igbo": {"word": "rie", "pronunciation": "ree-eh"},
        "yoruba": {"word": "je", "pronunciation": "jeh"},
        "benin": {"word": "re", "pronunciation": "reh"},
    },
    "dance": {
        "igala": {"word": "tido", "pronunciation": "tee-doh"},
        "hausa": {"word": "rawa", "pronunciation": "rah-wah"},
        "igbo": {"word": "gbaa egwu", "pronunciation": "gbah eh-gwoo"},
        "yoruba": {"word": "jo", "pronunciation": "joh"},
        "benin": {"word": "gbe", "pronunciation": "gbeh"},
    },
    "run": {
        "igala": {"word": "ule", "pronunciation": "oo-leh"},
        "hausa": {"word": "gudu", "pronunciation": "goo-doo"},
        "igbo": {"word": "gbaa oso", "pronunciation": "gbah oh-soh"},
        "yoruba": {"word": "sare", "pronunciation": "sah-reh"},
        "benin": {"word": "rhule", "pronunciation": "hroo-leh"},
    },
    "die": {
        "igala": {"word": "kwu", "pronunciation": "kwoo"},
        "hausa": {"word": "mutu", "pronunciation": "moo-too"},
        "igbo": {"word": "nwuo", "pronunciation": "nwoo-oh"},
        "yoruba": {"word": "ku", "pronunciation": "koo"},
        "benin": {"word": "wu", "pronunciation": "woo"},
    },
    "stand": {
        "igala": {"word": "dago", "pronunciation": "dah-goh"},
        "hausa": {"word": "tsaya", "pronunciation": "tsah-yah"},
        "igbo": {"word": "guzo", "pronunciation": "goo-zoh"},
        "yoruba": {"word": "duro", "pronunciation": "doo-roh"},
        "benin": {"word": "mudia", "pronunciation": "moo-dyah"},
    },
    "mad": {
        "igala": {"word": "imu", "pronunciation": "ee-moo"},
        "hausa": {"word": "hauka", "pronunciation": "how-kah"},
        "igbo": {"word": "ara", "pronunciation": "ah-rah"},
        "yoruba": {"word": "were", "pronunciation": "weh-reh"},
        "benin": {"word": "emwiamwe", "pronunciation": "eh-mwyah-mweh"},
    },
    "sit": {
        "igala": {"word": "gwugwu", "pronunciation": "gwoo-gwoo"},
        "hausa": {"word": "zauna", "pronunciation": "zow-nah"},
        "igbo": {"word": "nodu ala", "pronunciation": "noh-doo ah-lah"},
        "yoruba": {"word": "joko", "pronunciation": "joh-koh"},
        "benin": {"word": "tota", "pronunciation": "toh-tah"},
    },
    "drink": {
        "igala": {"word": "momi", "pronunciation": "moh-mee"},
        "hausa": {"word": "sha", "pronunciation": "shah"},
        "igbo": {"word": "nuo", "pronunciation": "noo-oh"},
        "yoruba": {"word": "mu", "pronunciation": "moo"},
        "benin": {"word": "won", "pronunciation": "wohn"},
    },
    "drive": {
        "igala": {"word": "gwa", "pronunciation": "gwah"},
        "hausa": {"word": "tuka", "pronunciation": "too-kah"},
        "igbo": {"word": "nyaa", "pronunciation": "nyah"},
        "yoruba": {"word": "wa oko", "pronunciation": "wah oh-koh"},
        "benin": {"word": "kpolo", "pronunciation": "kpoh-loh"},
    },
    "work": {
        "igala": {"word": "ukolo", "pronunciation": "oo-koh-loh"},
        "hausa": {"word": "aiki", "pronunciation": "eye-kee"},
        "igbo": {"word": "oru", "pronunciation": "oh-roo"},
        "yoruba": {"word": "ise", "pronunciation": "ee-sheh"},
        "benin": {"word": "iwina", "pronunciation": "ee-wee-nah"},
    },
    "give": {
        "igala": {"word": "du", "pronunciation": "doo"},
        "hausa": {"word": "ba", "pronunciation": "bah"},
        "igbo": {"word": "nye", "pronunciation": "nyeh"},
        "yoruba": {"word": "fun", "pronunciation": "foon"},
        "benin": {"word": "rhie", "pronunciation": "hree-eh"},
    },
    "up": {
        "igala": {"word": "ate", "pronunciation": "ah-teh"},
        "hausa": {"word": "sama", "pronunciation": "sah-mah"},
        "igbo": {"word": "elu", "pronunciation": "eh-loo"},
        "yoruba": {"word": "oke", "pronunciation": "oh-keh"},
        "benin": {"word": "ukhunmwun", "pronunciation": "oo-khoon-mwoon"},
    },
    "call": {
        "igala": {"word": "do", "pronunciation": "doh"},
        "hausa": {"word": "kira", "pronunciation": "kee-rah"},
        "igbo": {"word": "kpoo", "pronunciation": "kpoh"},
        "yoruba": {"word": "pe", "pronunciation": "kpeh"},
        "benin": {"word": "tie", "pronunciation": "tyeh"},
    },
    "laugh": {
        "igala": {"word": "anyi", "pronunciation": "ah-nyee"},
        "hausa": {"word": "dariya", "pronunciation": "dah-ree-yah"},
        "igbo": {"word": "chia ochi", "pronunciation": "chee-ah oh-chee"},
        "yoruba": {"word": "rerin", "pronunciation": "reh-reen"},
        "benin": {"word": "gie", "pronunciation": "gyeh"},
    },
    "want": {
        "igala": {"word": "tene", "pronunciation": "teh-neh"},
        "hausa": {"word": "so", "pronunciation": "soh"},
        "igbo": {"word": "choro", "pronunciation": "choh-roh"},
        "yoruba": {"word": "fe", "pronunciation": "feh"},
        "benin": {"word": "hoo", "pronunciation": "hoh"},
    },
    "morning": {
        "igala": {"word": "odudu", "pronunciation": "oh-doo-doo"},
        "hausa": {"word": "safe", "pronunciation": "sah-feh"},
        "igbo": {"word": "ututu", "pronunciation": "oo-too-too"},
        "yoruba": {"word": "owuro", "pronunciation": "oh-woo-roh"},
        "benin": {"word": "owie", "pronunciation": "oh-wyeh"},
    },
    "afternoon": {
        "igala": {"word": "oroka", "pronunciation": "oh-roh-kah"},
        "hausa": {"word": "rana", "pronunciation": "rah-nah"},
        "igbo": {"word": "ehihie", "pronunciation": "eh-hee-hyeh"},
        "yoruba": {"word": "osan", "pronunciation": "oh-sahn"},
        "benin": {"word": "avan", "pronunciation": "ah-vahn"},
    },
    "night": {
        "igala": {"word": "odu", "pronunciation": "oh-doo"},
        "hausa": {"word": "dare", "pronunciation": "dah-reh"},
        "igbo": {"word": "abali", "pronunciation": "ah-bah-lee"},
        "yoruba": {"word": "ale", "pronunciation": "ah-leh"},
        "benin": {"word": "ason", "pronunciation": "ah-sohn"},
    },
}





def translate_word():

    word = word_entry.get().strip().lower()
    language = language_box.get()

    if not word:
        result_label.config(text="Enter a word.")
        return

    if not language:
        result_label.config(text="Select a language.")
        return

    if word in translations:

        translation = translations[word][language]

        result_label.config(
            text=f"{language}: {translation['word']} "
                 f"({translation['pronunciation']})"
        )

        return

    result_label.config(text="Word not available.")





window = tk.Tk()

window.title("Translation System")
window.geometry("500x250")



language_label = tk.Label(
    window,
    text="Select Language:"
)

language_label.pack()

language_box = ttk.Combobox(
    window,
    values=languages,
    state="readonly"
)

language_box.pack()


word_label = tk.Label(
    window,
    text="Enter English Word:"
)

word_label.pack()

word_entry = tk.Entry(
    window,
    width=30
)

word_entry.pack()




translate_button = tk.Button(
    window,
    text="Translate",
    command=translate_word
)

translate_button.pack()


result_label = tk.Label(
    window,
    text=""
)

result_label.pack()


window.mainloop()
