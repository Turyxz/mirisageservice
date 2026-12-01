#!/usr/bin/env python3
"""Generate the static Mirisage site in it / en / si."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PHONE = "+393278824818"
PHONE_DISP = "+39 327 882 4818"
MAIL = "mirisagetaxiservice@gmail.com"
WA = "https://wa.me/393278824818"
ORIGIN = "https://mirisagetaxi.com"

LANGS = {
    "it": {"code": "it", "hreflang": "it", "dir": "", "name": "IT"},
    "en": {"code": "en", "hreflang": "en", "dir": "/en", "name": "EN"},
    "si": {"code": "si", "hreflang": "si", "dir": "/si", "name": "සිං"},
}

PAGES = {
    "home": {
        "it": "/",
        "en": "/en/",
        "si": "/si/",
    },
    "airport": {
        "it": "/ncc-aeroporto-verona/",
        "en": "/en/verona-airport-transfer/",
        "si": "/si/verona-airport/",
    },
    "veneto": {
        "it": "/ncc-veneto/",
        "en": "/en/#coverage",
        "si": "/si/#coverage",
    },
    "privacy": {
        "it": "/privacy.html",
        "en": "/en/privacy.html",
        "si": "/si/privacy.html",
    },
}


def wa(text: str) -> str:
    from urllib.parse import quote
    return f"{WA}?text={quote(text)}"


COPY = {
    "it": {
        "lang_label": "Italiano",
        "brand_sub": "NCC Verona",
        "nav_home": "Home",
        "nav_airport": "Aeroporto",
        "nav_veneto": "Veneto",
        "nav_contact": "Contatti",
        "cta_wa": "Scrivi su WhatsApp",
        "cta_call": "Chiama",
        "cta_mail": "Scrivi una mail",
        "menu": "Menu",
        "skip": "Vai al contenuto",
        "home": {
            "title": "NCC Verona | Noleggio con conducente, aeroporto Catullo e Veneto",
            "desc": "NCC a Verona: noleggio con conducente per città, aeroporto Valerio Catullo, Lago di Garda e Veneto. Prezzo concordato. Italiano, inglese e sinhala. WhatsApp +39 327 882 4818.",
            "og": "NCC a Verona — noleggio con conducente",
            "kicker": "Mirisage Service",
            "h1": "NCC a Verona",
            "lede": "Noleggio con conducente per la città, l’aeroporto Catullo e il Veneto. Prezzo fisso prima di partire.",
            "fact": "Sede a Verona. Si parla italiano, inglese e sinhala.",
            "intro_h": "Noleggio con conducente",
            "intro": "L’NCC è un’auto privata con autista, su prenotazione. Non c’è tassametro: la tariffa si accorda prima. Entriamo in ZTL. L’autista è Bimal Fernando.",
            "points": [
                "Prezzo concordato, senza tassametro",
                "Ritiro all’indirizzo che indichi",
                "Italiano, inglese e sinhala a bordo",
            ],
            "why_h": "Perché questo servizio",
            "why": "Un solo autista, una sola auto, una tratta chiara. Niente attese in aerostazione e niente parcheggio in centro. Scrivi su WhatsApp tratta, orario e numero di passeggeri: rispondiamo con il prezzo.",
            "serv_h": "Servizi",
            "cards": [
                ("Visita Verona", "Centro, Arena, hotel e stazione Porta Nuova.", "city"),
                ("NCC aeroporto Verona", "Catullo (VRN) e, su prenotazione, Venezia, Bergamo, Malpensa.", "airport"),
                ("Viaggi di lavoro", "Fiere, uffici, trasferte in Veneto e nel Nord Italia.", "work"),
            ],
            "cover_h": "Verona e il Veneto",
            "cover": "Partiamo da Verona. Copriamo provincia, Lago di Garda, Valpolicella, Vicenza, Padova, Venezia e gli aeroporti del Nord su prenotazione.",
            "places": [
                "Verona", "Aeroporto Catullo VRN", "Porta Nuova", "Lago di Garda",
                "Valpolicella", "Vicenza", "Padova", "Venezia", "Bergamo", "Malpensa",
            ],
            "faq_h": "Domande",
            "faq": [
                ("Che differenza c’è tra NCC e taxi?",
                 "Il taxi si ferma in strada e usa il tassametro. L’NCC si prenota, ha prezzo fisso e può accedere alle ZTL come servizio di noleggio con conducente."),
                ("Fate il transfer dall’aeroporto di Verona?",
                 "Sì, da e per l’aeroporto Valerio Catullo di Villafranca (VRN). Mandaci il numero di volo su WhatsApp."),
                ("In che lingue parlate?",
                 "Italiano, inglese e sinhala."),
            ],
            "contact_h": "Prenota una corsa",
            "contact": "Scrivi tratta, data, orario e passeggeri. Il prezzo arriva prima della conferma.",
            "label_phone": "Telefono",
            "label_mail": "Email",
            "label_addr": "Sede",
            "addr": "Via Sansovino 17/B, 37138 Verona",
            "owner": "Titolare: Bimal Fernando",
            "wa_text": "Ciao, vorrei un preventivo NCC a Verona.",
        },
        "airport": {
            "title": "NCC aeroporto Verona Catullo | Transfer VRN con autista",
            "desc": "Transfer NCC da e per l’aeroporto di Verona Valerio Catullo (VRN). Prezzo fisso, ritiro in aeroporto, WhatsApp +39 327 882 4818. Anche Venezia, Bergamo e Malpensa.",
            "og": "NCC aeroporto Verona Catullo",
            "h1": "NCC aeroporto Verona",
            "lede": "Transfer privato da e per l’aeroporto Valerio Catullo (VRN), Villafranca. Circa 12 km dal centro.",
            "body_h": "Come funziona il ritiro",
            "body": "Mandi numero di volo, destinazione e passeggeri. L’autista ti aspetta all’arrivo e ti porta all’indirizzo. Stesso schema in partenza: ritiro in hotel o a casa, arrivo al terminal. Su prenotazione anche Venezia Marco Polo, Bergamo Orio al Serio, Milano Malpensa e Linate.",
            "faq_h": "Aeroporto Catullo",
            "faq": [
                ("Quanto dista Catullo dal centro?",
                 "Circa 12 chilometri, 15–25 minuti a seconda del traffico."),
                ("Monitorate il volo?",
                 "Sì, se ci dai il numero di volo adattiamo l’orario di ritiro."),
            ],
            "wa_text": "Ciao, mi serve un transfer NCC da/per l’aeroporto di Verona Catullo.",
        },
        "veneto": {
            "title": "NCC Veneto | Autista da Verona per Garda, Venezia e province",
            "desc": "NCC in Veneto da Verona: Lago di Garda, Valpolicella, Vicenza, Padova, Venezia. Noleggio con conducente a giornata o per tratta. WhatsApp +39 327 882 4818.",
            "og": "NCC Veneto da Verona",
            "h1": "NCC in Veneto",
            "lede": "Tratte e giornate con autista da Verona verso Garda, Valpolicella, Vicenza, Padova e Venezia.",
            "body_h": "Tratte richieste",
            "body": "Oltre alla città: Peschiera, Sirmione, Lazise, Bardolino, cantine in Valpolicella, Vicenza, Padova, Venezia e le fiere di VeronaFiere. Tariffa a tratta o a disposizione oraria, sempre concordata prima.",
            "faq_h": "Fuori Verona",
            "faq": [
                ("Andate al Lago di Garda?",
                 "Sì, sponda veronese e oltre, su prenotazione."),
                ("Si può prendere l’auto per una giornata?",
                 "Sì, disposizione oraria. Scrivi orario di inizio, fine e itinerario."),
            ],
            "wa_text": "Ciao, vorrei un NCC in Veneto partendo da Verona.",
        },
        "privacy": {
            "title": "Privacy | Mirisage Service NCC",
            "desc": "Informativa privacy di Mirisage Service, NCC a Verona.",
            "h1": "Privacy",
            "body": """<p>Questo sito non profila i visitatori e non usa cookie di marketing. Non è installata alcuna analitica di terze parti.</p>
<p>Se ci scrivi su WhatsApp, telefono o email, trattiamo nome, recapito e i dati della corsa solo per rispondere e svolgere il servizio. Base: contratto o misure precontrattuali. Conservazione: il tempo della pratica e gli obblighi di legge.</p>
<p>I font del sito arrivano da Bunny Fonts, non da Google.</p>
<p>Diritti GDPR (accesso, rettifica, cancellazione, limitazione, opposizione, portabilità): scrivi a <a href="mailto:MAIL">MAIL</a>.</p>
<p><strong>Titolare:</strong> Bimal Fernando<br>
<strong>Sede:</strong> Via Sansovino 17/B, 37138 Verona, Italia</p>""",
        },
        "footer": "Mirisage Service NCC, Verona.",
        "privacy_link": "Privacy",
    },
    "en": {
        "lang_label": "English",
        "brand_sub": "Chauffeur, Verona",
        "nav_home": "Home",
        "nav_airport": "Airport",
        "nav_veneto": "Veneto",
        "nav_contact": "Contact",
        "cta_wa": "Message on WhatsApp",
        "cta_call": "Call",
        "cta_mail": "Send an email",
        "menu": "Menu",
        "skip": "Skip to content",
        "home": {
            "title": "Verona chauffeur | Private driver, Catullo airport and Veneto",
            "desc": "Private hire with driver in Verona: city rides, Verona Airport (Catullo VRN), Lake Garda and Veneto. Agreed fare. Italian, English and Sinhala. WhatsApp +39 327 882 4818.",
            "og": "Chauffeur service in Verona",
            "kicker": "Mirisage Service",
            "h1": "Chauffeur service in Verona",
            "lede": "Private car with driver for the city, Verona Airport (Catullo) and Veneto. Fare agreed before you ride.",
            "fact": "Based in Verona. Italian, English and Sinhala spoken.",
            "intro_h": "Hire with driver",
            "intro": "This is an NCC service: a booked private car, not a street taxi. There is no meter. The price is set first. We can enter limited-traffic zones. Your driver is Bimal Fernando.",
            "points": [
                "Agreed fare, no meter",
                "Pick-up at the address you give",
                "Italian, English and Sinhala in the car",
            ],
            "why_h": "What you get",
            "why": "One driver, one car, a route you already priced. No rank queues at the airport and no parking in the centre. Send the route, time and passenger count on WhatsApp; we reply with the fare.",
            "serv_h": "Services",
            "cards": [
                ("Verona city", "Centre, Arena, hotels and Porta Nuova station.", "city"),
                ("Verona airport transfer", "Catullo (VRN) and, on request, Venice, Bergamo, Malpensa.", "airport"),
                ("Business travel", "Fairs, offices and trips across Veneto and northern Italy.", "work"),
            ],
            "cover_h": "Verona and Veneto",
            "cover": "We start from Verona. Coverage includes the province, Lake Garda, Valpolicella, Vicenza, Padua, Venice and northern airports by booking.",
            "places": [
                "Verona", "Catullo Airport VRN", "Porta Nuova", "Lake Garda",
                "Valpolicella", "Vicenza", "Padua", "Venice", "Bergamo", "Malpensa",
            ],
            "faq_h": "Questions",
            "faq": [
                ("NCC versus a taxi?",
                 "A taxi can be hailed and runs a meter. NCC is booked in advance, uses a fixed fare, and may enter limited-traffic zones as a licensed chauffeur service."),
                ("Do you serve Verona Airport?",
                 "Yes. Pick-up and drop-off at Valerio Catullo (VRN). Send the flight number on WhatsApp."),
                ("Which languages?",
                 "Italian, English and Sinhala."),
            ],
            "contact_h": "Book a car",
            "contact": "Send route, date, time and passengers. You get the price before you confirm.",
            "label_phone": "Phone",
            "label_mail": "Email",
            "label_addr": "Address",
            "addr": "Via Sansovino 17/B, 37138 Verona, Italy",
            "owner": "Operator: Bimal Fernando",
            "wa_text": "Hello, I would like a chauffeur quote in Verona.",
        },
        "airport": {
            "title": "Verona airport transfer | Private driver to Catullo VRN",
            "desc": "Private transfer to and from Verona Airport Valerio Catullo (VRN). Fixed fare, meet and greet. WhatsApp +39 327 882 4818. Venice, Bergamo and Malpensa on request.",
            "og": "Verona airport chauffeur transfer",
            "h1": "Verona airport transfer",
            "lede": "Private car to and from Valerio Catullo Airport (VRN), Villafranca. About 12 km from the centre.",
            "body_h": "Airport pick-up",
            "body": "Send flight number, drop-off address and passenger count. The driver waits at arrivals. For departures we collect you at the hotel or home and take you to the terminal. Venice Marco Polo, Bergamo, Milan Malpensa and Linate by booking.",
            "faq_h": "Catullo airport",
            "faq": [
                ("How far is Catullo from the centre?",
                 "About 12 kilometres, 15–25 minutes depending on traffic."),
                ("Do you track the flight?",
                 "Yes, if you send the flight number we adjust pick-up time."),
            ],
            "wa_text": "Hello, I need a private transfer to or from Verona Airport Catullo.",
        },
        "privacy": {
            "title": "Privacy | Mirisage Service NCC",
            "desc": "Privacy notice for Mirisage Service, chauffeur hire in Verona.",
            "h1": "Privacy",
            "body": """<p>This site does not profile visitors and does not use marketing cookies. No third-party analytics is installed.</p>
<p>If you write on WhatsApp, phone or email, we use your name, contact details and trip data only to reply and run the booking. Legal basis: contract or pre-contract steps. We keep the data for the job and as the law requires.</p>
<p>Fonts are served by Bunny Fonts, not Google.</p>
<p>GDPR rights (access, rectification, erasure, restriction, objection, portability): email <a href="mailto:MAIL">MAIL</a>.</p>
<p><strong>Controller:</strong> Bimal Fernando<br>
<strong>Address:</strong> Via Sansovino 17/B, 37138 Verona, Italy</p>""",
        },
        "footer": "Mirisage Service NCC, Verona.",
        "privacy_link": "Privacy",
    },
    "si": {
        "lang_label": "සිංහල",
        "brand_sub": "වෙරෝනා NCC",
        "nav_home": "මුල් පිටුව",
        "nav_airport": "ගුවන්තොටුපළ",
        "nav_veneto": "වෙනෙටෝ",
        "nav_contact": "සම්බන්ධ වන්න",
        "cta_wa": "WhatsApp පණිවිඩයක්",
        "cta_call": "අමතන්න",
        "cta_mail": "විද්‍යුත් තැපෑල",
        "menu": "මෙනුව",
        "skip": "අන්තර්ගතයට යන්න",
        "home": {
            "title": "වෙරෝනා NCC | රියදුරු සමඟ වාහනයක්, කැටුලෝ ගුවන්තොටුපළ සහ වෙනෙටෝ",
            "desc": "ඉතාලියේ වෙරෝනා නගරයේ NCC / රියදුරු සමඟ පෞද්ගලික වාහන සේවාව. නගරය, කැටුලෝ ගුවන්තොටුපළ, ගාර්ඩා වැව සහ වෙනෙටෝ. මිල කලින් එකඟ වේ. සිංහල, ඉංග්‍රීසි, ඉතාලි. WhatsApp +39 327 882 4818.",
            "og": "වෙරෝනා නගරයේ NCC සේවාව",
            "kicker": "Mirisage Service",
            "h1": "වෙරෝනා නගරයේ NCC සේවාව",
            "lede": "නගරයට, කැටුලෝ ගුවන්තොටුපළට සහ වෙනෙටෝ ප්‍රාන්තයට රියදුරු සමඟ පෞද්ගලික වාහනයක්. මිල ගමනට පෙර එකඟ වේ.",
            "fact": "වෙරෝනා නගරයේ ස්ථානගතයි. සිංහල, ඉංග්‍රීසි සහ ඉතාලි කතා කරයි.",
            "intro_h": "රියදුරු සමඟ වාහන කුලිය",
            "intro": "මෙය ඉතාලි NCC සේවාවකි: වීදියෙන් අල්ලන ටැක්සියක් නොවේ, කලින් වෙන්කරන පෞද්ගලික රථයකි. මීටරයක් නැත. මිල කලින් තීරණය වේ. නගර ZTL කලාපවලට ඇතුළු විය හැක. රියදුරු: Bimal Fernando.",
            "points": [
                "මීටරයක් නැත, මිල කලින් එකඟයි",
                "ඔබ කියන ලිපිනයෙන් රැගෙන යයි",
                "රථයේ සිංහල, ඉංග්‍රීසි සහ ඉතාලි",
            ],
            "why_h": "ඔබට ලැබෙන්නේ",
            "why": "එක රියදුරෙක්, එක රථයක්, දැනටමත් මිල දැනගත් මාර්ගයක්. ගුවන්තොටුපළ පෝලිම් නැත. WhatsApp එකෙන් මාර්ගය, වේලාව සහ මගීන් ගණන එවන්න; මිල ආපසු කියනවා.",
            "serv_h": "සේවාවන්",
            "cards": [
                ("වෙරෝනා නගරය", "නගර මධ්‍යය, Arena, හෝටල් සහ Porta Nuova දුම්රිය ස්ථානය.", "city"),
                ("ගුවන්තොටුපළ ප්‍රවාහනය", "කැටුලෝ (VRN). ඉල්ලීම මත වෙනීසිය, බර්ගාමෝ, මල්පෙන්සා.", "airport"),
                ("ව්‍යාපාරික ගමන්", "ප්‍රදර්ශන, කාර්යාල සහ වෙනෙටෝ / උතුරු ඉතාලිය.", "work"),
            ],
            "cover_h": "වෙරෝනා සහ වෙනෙටෝ",
            "cover": "පිටත්වීම වෙරෝනාවෙනි. පළාත, ගාර්ඩා වැව, වල්පොලිචෙල්ලා, විචෙන්සා, පදෝවා, වෙනීසිය සහ උතුරු ගුවන්තොටුපළ වෙන්කිරීමෙන්.",
            "places": [
                "වෙරෝනා", "කැටුලෝ VRN", "Porta Nuova", "ගාර්ඩා වැව",
                "Valpolicella", "Vicenza", "Padova", "Venezia", "Bergamo", "Malpensa",
            ],
            "faq_h": "ප්‍රශ්න",
            "faq": [
                ("NCC සහ ටැක්සියෙන් වෙනස කුමක්ද?",
                 "ටැක්සිය වීදියෙන් අල්ලයි, මීටරය යයි. NCC කලින් වෙන් කරයි, මිල එකඟයි, බලපත්‍රලත් රියදුරු සේවාවක් ලෙස ZTL කලාපවලට යයි."),
                ("වෙරෝනා ගුවන්තොටුපළට යනවාද?",
                 "ඔව්. Valerio Catullo (VRN) වෙතින් සහ වෙත. WhatsApp එකෙන් ගුවන් යානා අංකය එවන්න."),
                ("කුමන භාෂාද?",
                 "සිංහල, ඉංග්‍රීසි සහ ඉතාලි."),
            ],
            "contact_h": "රථයක් වෙන් කරන්න",
            "contact": "මාර්ගය, දිනය, වේලාව සහ මගීන් එවන්න. තහවුරුවට පෙර මිල ලැබේ.",
            "label_phone": "දුරකථනය",
            "label_mail": "විද්‍යුත් තැපෑල",
            "label_addr": "ලිපිනය",
            "addr": "Via Sansovino 17/B, 37138 Verona, Italy",
            "owner": "හිමිකරු: Bimal Fernando",
            "wa_text": "ආයුබෝවන්, වෙරෝනා NCC සේවාවට මිල ගණන් ඉල්ලන්න කැමතියි.",
        },
        "airport": {
            "title": "වෙරෝනා ගුවන්තොටුපළ NCC | කැටුලෝ VRN පෞද්ගලික රියදුරු",
            "desc": "වෙරෝනා Valerio Catullo (VRN) ගුවන්තොටුපළට සහ එයින් NCC ප්‍රවාහනය. ස්ථිර මිල. WhatsApp +39 327 882 4818.",
            "og": "වෙරෝනා ගුවන්තොටුපළ ප්‍රවාහනය",
            "h1": "වෙරෝනා ගුවන්තොටුපළ ප්‍රවාහනය",
            "lede": "Valerio Catullo (VRN), Villafranca වෙතින් සහ වෙත පෞද්ගලික රථය. නගරයෙන් කිලෝමීටර් 12ක් පමණ.",
            "body_h": "ගුවන්තොටුපළේදී රැගෙන යාම",
            "body": "ගුවන් යානා අංකය, යන ලිපිනය සහ මගීන් එවන්න. රියදුරු පැමිණීමේදී බලා සිටී. පිටත්වීමේදී හෝටලයෙන් හෝ ගෙදරින් රැගෙන terminal එකට යයි. වෙනීසිය, බර්ගාමෝ, මල්පෙන්සා ඉල්ලීම මත.",
            "faq_h": "කැටුලෝ ගුවන්තොටුපළ",
            "faq": [
                ("නගරයට කොපමණ දුරක්ද?",
                 "කිලෝමීටර් 12ක් පමණ, තදබදය අනුව මිනිත්තු 15–25."),
                ("ගුවන් යානාව බලනවාද?",
                 "ඔව්, අංකය එවුවොත් රැගෙන යන වේලාව හදාගනිමු."),
            ],
            "wa_text": "ආයුබෝවන්, වෙරෝනා කැටුලෝ ගුවන්තොටුපළ NCC ප්‍රවාහනයක් අවශ්‍යයි.",
        },
        "privacy": {
            "title": "රහස්‍යතාව | Mirisage Service NCC",
            "desc": "වෙරෝනා Mirisage Service රහස්‍යතා දැන්වීම.",
            "h1": "රහස්‍යතා ප්‍රතිපත්තිය",
            "body": """<p>මෙම අඩවිය අමුත්තන් පැතිකඩගත නොකරයි. අලෙවි කුකී නැත. තෙවන පාර්ශව විශ්ලේෂණ නැත.</p>
<p>WhatsApp, දුරකථනය හෝ විද්‍යුත් තැපෑලෙන් ලියූ විට නම, සම්බන්ධතා සහ ගමන් දත්ත පිළිතුරු දීමට සහ සේවාව කිරීමට පමණක් යොදාගනී. නීතිමය පදනම: ගිවිසුම හෝ ඊට පෙර පියවර. තබාගැනීම: එම කාර්යය සහ නීතිය ඉල්ලන කාලය.</p>
<p>අකුරු Bunny Fonts මගිනි, Google නොවේ.</p>
<p>GDPR අයිතිවාසිකම්: <a href="mailto:MAIL">MAIL</a> වෙත ලියන්න.</p>
<p><strong>පාලක:</strong> Bimal Fernando<br>
<strong>ලිපිනය:</strong> Via Sansovino 17/B, 37138 Verona, Italy</p>""",
        },
        "footer": "Mirisage Service NCC, වෙරෝනා.",
        "privacy_link": "රහස්‍යතාව",
    },
}


def hrefs(page: str, lang: str) -> str:
    tags = []
    for code, meta in LANGS.items():
        url = ORIGIN + PAGES[page][code]
        tags.append(f'<link rel="alternate" hreflang="{meta["hreflang"]}" href="{url}">')
    tags.append(f'<link rel="alternate" hreflang="x-default" href="{ORIGIN + PAGES[page]["it"]}">')
    tags.append(f'<link rel="canonical" href="{ORIGIN + PAGES[page][lang]}">')
    return "\n    ".join(tags)


def langs_nav(page: str, lang: str) -> str:
    items = []
    for code, meta in LANGS.items():
        url = PAGES[page][code]
        cur = ' aria-current="true"' if code == lang else ""
        items.append(f'<li><a href="{url}"{cur} lang="{code}">{meta["name"]}</a></li>')
    return "<ul class='langs'>" + "".join(items) + "</ul>"


def schema(lang: str, page: str) -> str:
    c = COPY[lang]["home"]
    page_url = ORIGIN + PAGES[page][lang]
    import json
    data = {
        "@context": "https://schema.org",
        "@type": "LimousineService",
        "name": "Mirisage Service NCC",
        "url": ORIGIN + "/",
        "image": ORIGIN + "/img/elegant.jpeg",
        "telephone": PHONE_DISP,
        "email": MAIL,
        "priceRange": "€€",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "Via Sansovino 17/B",
            "addressLocality": "Verona",
            "postalCode": "37138",
            "addressRegion": "VR",
            "addressCountry": "IT",
        },
        "geo": {"@type": "GeoCoordinates", "latitude": 45.4384, "longitude": 10.9916},
        "areaServed": [
            {"@type": "City", "name": "Verona"},
            {"@type": "AdministrativeArea", "name": "Veneto"},
            {"@type": "Airport", "name": "Verona Villafranca Airport", "iataCode": "VRN"},
        ],
        "availableLanguage": ["Italian", "English", "Sinhala"],
        "sameAs": [ORIGIN + "/"],
        "hasMap": "https://www.openstreetmap.org/search?query=Via%20Sansovino%20Verona",
    }
    graph = [data]
    src = COPY[lang].get(page, {})
    faq = src.get("faq") if page in ("home", "airport", "veneto") else None
    if faq:
        graph.append({
            "@type": "FAQPage",
            "@id": page_url + "#faq",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": q,
                    "acceptedAnswer": {"@type": "Answer", "text": a},
                }
                for q, a in faq
            ],
        })
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False) + "</script>"


def head(lang: str, page: str, extra_title=None) -> str:
    block = COPY[lang][page]
    title = block["title"]
    desc = block["desc"]
    og = block.get("og", title)
    url = ORIGIN + PAGES[page][lang]
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{title}</title>
    <meta name="description" content="{desc}">
    <meta name="theme-color" content="#102033">
    <meta property="og:type" content="website">
    <meta property="og:title" content="{og}">
    <meta property="og:description" content="{desc}">
    <meta property="og:url" content="{url}">
    <meta property="og:image" content="{ORIGIN}/img/elegant.jpeg">
    <meta property="og:locale" content="{'it_IT' if lang=='it' else 'en_GB' if lang=='en' else 'si_LK'}">
    <meta name="twitter:card" content="summary_large_image">
    {hrefs(page, lang)}
    <link rel="icon" href="/img/logo.png?v=2" type="image/png">
    <link rel="apple-touch-icon" href="/img/logo.png?v=2">
    <link rel="preconnect" href="https://fonts.bunny.net">
    <link rel="stylesheet" href="https://fonts.bunny.net/css?family=fraunces:600,700|source-sans-3:400,600|noto-sans-sinhala:400,600,700&display=swap">
    <link rel="stylesheet" href="/css/site.css?v=4">
    {schema(lang, page)}
</head>"""


def header(lang: str, page: str) -> str:
    c = COPY[lang]
    wa_text = COPY[lang][page if page in COPY[lang] and isinstance(COPY[lang][page], dict) and "wa_text" in COPY[lang][page] else "home"]["wa_text"]
    return f"""<body>
<a class="skip" href="#main">{c['skip']}</a>
<header class="site-header">
  <div class="wrap nav">
    <a class="brand" href="{PAGES['home'][lang]}">
      <img src="/img/logo.png?v=2" alt="Mirisage Service">
      <span class="brand-name">Mirisage Service<br>{c['brand_sub']}</span>
    </a>
    <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="nav-panel" aria-label="{c['menu']}"><span></span><span></span><span></span></button>
    <div class="nav-panel" id="nav-panel">
      <ul class="nav-links">
        <li><a href="{PAGES['home'][lang]}">{c['nav_home']}</a></li>
        <li><a href="{PAGES['airport'][lang]}">{c['nav_airport']}</a></li>
        <li><a href="{PAGES['veneto'][lang]}">{c['nav_veneto']}</a></li>
        <li><a href="{PAGES['home'][lang]}#contact">{c['nav_contact']}</a></li>
      </ul>
      {langs_nav(page, lang)}
    </div>
    <a class="btn btn-primary" href="{wa(wa_text)}">{c['cta_wa']}</a>
  </div>
</header>"""


def footer(lang: str) -> str:
    c = COPY[lang]
    return f"""<footer class="site-footer">
  <div class="wrap foot">
    <p>{c['footer']} © 2026<br>{COPY[lang]['home']['addr']}</p>
    <p><a href="{PAGES['privacy'][lang]}">{c['privacy_link']}</a>
       · <a href="tel:{PHONE}">{PHONE_DISP}</a></p>
  </div>
</footer>
<div class="phone-bar">
  <a class="btn btn-primary" href="{wa(COPY[lang]['home']['wa_text'])}">{c['cta_wa']}</a>
  <a class="btn btn-navy" href="tel:{PHONE}">{c['cta_call']}</a>
</div>
<script src="/js/site.js" defer></script>
</body>
</html>"""


def faq_html(items) -> str:
    bits = ['<div class="faq">']
    for q, a in items:
        bits.append(f"<details><summary>{q}</summary><p>{a}</p></details>")
    bits.append("</div>")
    return "\n".join(bits)


def home_page(lang: str) -> str:
    c = COPY[lang]
    h = c["home"]
    card_href = {"city": PAGES["home"][lang] + "#services", "airport": PAGES["airport"][lang], "work": PAGES["veneto"][lang]}
    imgs = {"city": "/img/image1.jpeg", "airport": "/img/image2.jpeg", "work": "/img/image3.jpeg"}
    cards = []
    for title, text, key in h["cards"]:
        cards.append(
            f'<a class="card" href="{card_href[key]}"><img src="{imgs[key]}" alt=""><div class="card-body"><h3>{title}</h3><p>{text}</p></div></a>'
        )
    points = "".join(f"<li>{p}</li>" for p in h["points"])
    places = "".join(f"<span>{p}</span>" for p in h["places"])
    return f"""{head(lang, "home")}
{header(lang, "home")}
<main id="main">
  <section class="hero">
    <img src="/img/elegant.jpeg" alt="">
    <div class="wrap hero-copy">
      <p class="kicker">{h['kicker']}</p>
      <h1>{h['h1']}</h1>
      <p class="lede">{h['lede']}</p>
      <p class="fact">{h['fact']}</p>
      <div class="hero-actions">
        <a class="btn btn-primary" href="{wa(h['wa_text'])}">{c['cta_wa']}</a>
        <a class="btn btn-ghost" href="tel:{PHONE}">{c['cta_call']}</a>
      </div>
    </div>
  </section>
  <section class="section">
    <div class="wrap split">
      <div>
        <h2>{h['intro_h']}</h2>
        <p>{h['intro']}</p>
        <ul class="points">{points}</ul>
      </div>
      <img src="/img/perchemirisage.jpeg" alt="">
    </div>
  </section>
  <section class="section section-alt" id="services">
    <div class="wrap">
      <h2>{h['serv_h']}</h2>
      <div class="cards">{''.join(cards)}</div>
    </div>
  </section>
  <section class="section" id="coverage">
    <div class="wrap">
      <h2>{h['cover_h']}</h2>
      <p class="lede">{h['cover']}</p>
      <div class="destinations">{places}</div>
    </div>
  </section>
  <section class="section section-alt">
    <div class="wrap">
      <h2>{h['why_h']}</h2>
      <p class="lede">{h['why']}</p>
    </div>
  </section>
  <section class="section">
    <div class="wrap">
      <h2>{h['faq_h']}</h2>
      {faq_html(h['faq'])}
    </div>
  </section>
  <section class="section section-alt" id="contact">
    <div class="wrap">
      <h2>{h['contact_h']}</h2>
      <p class="lede">{h['contact']}</p>
      <div class="contact-grid">
        <div>
          <dl>
            <dt>{h['label_phone']}</dt><dd><a href="tel:{PHONE}">{PHONE_DISP}</a></dd>
            <dt>WhatsApp</dt><dd><a href="{wa(h['wa_text'])}">{PHONE_DISP}</a></dd>
            <dt>{h['label_mail']}</dt><dd><a href="mailto:{MAIL}">{MAIL}</a></dd>
            <dt>{h['label_addr']}</dt><dd>{h['addr']}<br>{h['owner']}</dd>
          </dl>
        </div>
        <div>
          <a class="btn btn-primary" href="{wa(h['wa_text'])}">{c['cta_wa']}</a>
          <p style="margin-top:1rem"><a class="btn btn-navy" href="tel:{PHONE}">{c['cta_call']}</a></p>
        </div>
      </div>
    </div>
  </section>
</main>
{footer(lang)}"""


def inner_page(lang: str, key: str) -> str:
    c = COPY[lang]
    h = c["home"]
    p = c[key]
    img = "/img/image2.jpeg" if key == "airport" else "/img/image1.jpeg"
    return f"""{head(lang, key)}
{header(lang, key)}
<main id="main">
  <section class="hero" style="min-height:70svh">
    <img src="{img}" alt="">
    <div class="wrap hero-copy">
      <p class="kicker">{h['kicker']}</p>
      <h1>{p['h1']}</h1>
      <p class="lede">{p['lede']}</p>
      <div class="hero-actions">
        <a class="btn btn-primary" href="{wa(p['wa_text'])}">{c['cta_wa']}</a>
        <a class="btn btn-ghost" href="tel:{PHONE}">{c['cta_call']}</a>
      </div>
    </div>
  </section>
  <section class="section">
    <div class="wrap split">
      <div>
        <h2>{p['body_h']}</h2>
        <p>{p['body']}</p>
      </div>
      <img src="/img/elegant.jpeg" alt="">
    </div>
  </section>
  <section class="section section-alt">
    <div class="wrap">
      <h2>{p['faq_h']}</h2>
      {faq_html(p['faq'])}
    </div>
  </section>
  <section class="section" id="contact">
    <div class="wrap">
      <h2>{h['contact_h']}</h2>
      <p class="lede">{h['contact']}</p>
      <p><a class="btn btn-primary" href="{wa(p['wa_text'])}">{c['cta_wa']}</a>
         <a class="btn btn-navy" href="tel:{PHONE}">{c['cta_call']}</a></p>
    </div>
  </section>
</main>
{footer(lang)}"""


def privacy_page(lang: str) -> str:
    c = COPY[lang]
    p = c["privacy"]
    body = p["body"].replace("MAIL", MAIL)
    # privacy uses a lighter head without FAQ schema of home
    html_head = head(lang, "privacy")
    return f"""{html_head}
{header(lang, "privacy")}
<main id="main" class="section">
  <div class="wrap" style="max-width:40rem">
    <h1>{p['h1']}</h1>
    {body}
  </div>
</main>
{footer(lang)}"""


def write(path: Path, text: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print("wrote", path.relative_to(ROOT))


def sitemap():
    urls = []
    for page, langs in PAGES.items():
        for lang, path in langs.items():
            if "#" in path:
                continue
            urls.append(f"""  <url>
    <loc>{ORIGIN}{path}</loc>
    <changefreq>weekly</changefreq>
    <priority>{'1.0' if page=='home' and lang=='it' else '0.8'}</priority>
  </url>""")
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(urls) + "\n</urlset>\n"
    write(ROOT / "sitemap.xml", xml)


def robots():
    write(ROOT / "robots.txt", f"""User-agent: *
Allow: /
Sitemap: {ORIGIN}/sitemap.xml
""")


def main():
    write(ROOT / "index.html", home_page("it"))
    write(ROOT / "en" / "index.html", home_page("en"))
    write(ROOT / "si" / "index.html", home_page("si"))
    write(ROOT / "ncc-aeroporto-verona" / "index.html", inner_page("it", "airport"))
    write(ROOT / "en" / "verona-airport-transfer" / "index.html", inner_page("en", "airport"))
    write(ROOT / "si" / "verona-airport" / "index.html", inner_page("si", "airport"))
    write(ROOT / "ncc-veneto" / "index.html", inner_page("it", "veneto"))
    write(ROOT / "privacy.html", privacy_page("it"))
    write(ROOT / "en" / "privacy.html", privacy_page("en"))
    write(ROOT / "si" / "privacy.html", privacy_page("si"))
    sitemap()
    robots()
    key = "b65f0f96-9505-42d0-8251-0d433c1152cf"
    write(ROOT / f"{key}.txt", key + "\n")


if __name__ == "__main__":
    main()
