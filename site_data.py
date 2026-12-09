"""Données du site : configuration, textes d'interface FR/EN, métadonnées des pages."""
import datetime

CONFIG = {
    # identité et lieu (exemple : à remplacer par les vraies informations du client)
    "NOM": "Le Pied-à-terre",
    "DOMAINE": "exemple-appartement.fr",
    "VILLE": "Lyon", "VILLE_A": "à Lyon", "VILLE_DE": "de Lyon", "VILLE_SLUG": "lyon",
    "QUARTIER": "Croix-Rousse", "QUARTIER_SLUG": "croix-rousse",
    "REGION": "Auvergne-Rhône-Alpes", "GEO_REGION": "FR-ARA",
    "RUE": "12 rue de l'Exemple", "CP": "69004", "LAT": "45.7740", "LON": "4.8320",
    "TEL": "06 00 00 00 00", "TEL_EN": "+33 6 00 00 00 00", "TEL_INTL": "+33600000000",
    "EMAIL": "contact@exemple-appartement.fr",
    # hôte
    "HOTE": "Camille", "HOTE_INITIALE": "C", "HOTE_NOM_COMPLET": "Camille Exemple",
    # logement
    "SURFACE": "52", "COUCHAGES": "4",
    "ETAGE": "2e étage", "ETAGE_EN": "2nd floor", "ETAGE_NUM": "2e", "ETAGE_NUM_EN": "2nd",
    "TRAJET_COURT": "4 minutes à pied", "TRAJET_COURT_EN": "a 4-minute walk",
    # tarifs (exemples)
    "PRIX": "79", "PRIX_SEMAINE": "69", "PRIX_MOIS": "1\u00a0390", "MENAGE": "45", "CAUTION": "300", "ACOMPTE": "30",
    # textes locaux
    "TRAJET_GARE": "Depuis la gare de Lyon-Part-Dieu, comptez environ 20 minutes en transports en commun (métro puis ligne C). Depuis Lyon-Perrache, environ 25 minutes. Le propriétaire vous envoie l'itinéraire exact avec la confirmation.",
    "TRAJET_GARE_EN": "From Lyon Part-Dieu station, allow about 20 minutes by public transport (metro, then line C). From Lyon Perrache, about 25 minutes. The owner sends you the exact route with your confirmation.",
    "PARKING": "Un parking public se trouve à 4 minutes à pied. Le propriétaire indique les places gratuites autour de l'immeuble au moment de la réservation.",
    "PARKING_EN": "A public car park is a 4-minute walk away. The owner tells you about the free spaces around the building when you book.",
    "QUARTIER_TEXTE": "Une colline vivante, avec ses commerces de proximité, son marché et ses ruelles, à quelques minutes du centre.",
    "QUARTIER_TEXTE_EN": "A lively hill with local shops, a market and winding streets, a few minutes from the centre.",
    # légal (exemples à remplacer)
    "REG_NUM": "à renseigner", "SIRET": "à renseigner",
    "HEBERGEUR": "À renseigner (nom et adresse de l'hébergeur du site).",
    "MEDIATEUR": "à renseigner (nom et coordonnées du médiateur)",
    # réseaux et mesure : laisser vide tant que le client n'a pas de fiche / compte
    "GBP_URL": "", "INSTAGRAM": "", "FACEBOOK": "",
    "PLAUSIBLE_DOMAIN": "",   # ex. "exemple-appartement.fr" pour activer la mesure sans cookies
    "GSC_TOKEN": "",          # jeton de validation Google Search Console
    "NOINDEX": "1",           # "1" = maquette non indexée par Google ; mettre "" à la mise en ligne définitive
    "ANNEE": str(datetime.date.today().year),
}

TITLE_SUFFIX = " | {{NOM}}"

PAGES = {
    "home": {
        "fr": {"file": "index.html", "content": "home", "crumb": "Accueil",
               "title": "Appartement meublé {{VILLE_A}} ({{QUARTIER}}) | Location directe",
               "desc": "Appartement meublé de {{SURFACE}} m² {{VILLE_A}}, quartier {{QUARTIER}} : {{COUCHAGES}} couchages, wifi fibre, cuisine équipée. Réservez en direct, de 2 nuits à 3 mois, dès {{PRIX}} € la nuit."},
        "en": {"file": "index.html", "content": "home", "crumb": "Home",
               "title": "Furnished apartment in {{VILLE}} ({{QUARTIER}}) | Book direct",
               "desc": "Furnished {{SURFACE}} m² apartment in {{QUARTIER}}, {{VILLE}}: sleeps {{COUCHAGES}}, fibre wifi, equipped kitchen. Book direct from 2 nights to 3 months, from €{{PRIX}} a night."},
    },
    "quartier": {
        "fr": {"file": "le-quartier-{{QUARTIER_SLUG}}.html", "content": "quartier", "crumb": "Le quartier",
               "title": "Quartier {{QUARTIER}} {{VILLE_A}} : transports, marché, à voir",
               "desc": "Métro, marché, Mur des Canuts et distances à pied : tout savoir sur le quartier {{QUARTIER}} {{VILLE_A}} avant de réserver l'appartement.",
               "h1": "Le quartier {{QUARTIER}}, {{VILLE_DE}}", "sub": "Métro, marché et ruelles à pied depuis l'appartement.",
               "hero": "village-eglise", "hero_alt": "Clocher et toits en tuiles du quartier"},
        "en": {"file": "neighbourhood-{{QUARTIER_SLUG}}.html", "content": "quartier", "crumb": "The neighbourhood",
               "title": "{{QUARTIER}} neighbourhood, {{VILLE}}: transport, market, sights",
               "desc": "Metro, market, the Mur des Canuts and walking distances: all about the {{QUARTIER}} neighbourhood in {{VILLE}} before you book the apartment.",
               "h1": "The {{QUARTIER}} neighbourhood in {{VILLE}}", "sub": "Metro, market and lanes on foot from the apartment.",
               "hero": "village-eglise", "hero_alt": "Bell tower and tiled roofs of the neighbourhood"},
    },
    "pro": {
        "fr": {"file": "sejour-professionnel-{{VILLE_SLUG}}.html", "content": "pro", "crumb": "Séjour professionnel",
               "title": "Appartement meublé pour séjour pro {{VILLE_A}} | {{NOM}}",
               "desc": "Wifi fibre, bureau, facture nominative et arrivée tardive : un appartement meublé {{VILLE_A}} pour une mission de 2 nuits à plusieurs semaines.",
               "h1": "Séjour professionnel {{VILLE_A}}", "sub": "Wifi fibre, bureau et facture nominative, avec un tarif qui baisse selon la durée.",
               "hero": "chambre-bureau", "hero_alt": "Bureau en bois près de la fenêtre dans la chambre"},
        "en": {"file": "business-stay-{{VILLE_SLUG}}.html", "content": "pro", "crumb": "Business stay",
               "title": "Furnished apartment for business stays in {{VILLE}} | {{NOM}}",
               "desc": "Fibre wifi, desk, named invoice and late arrival: a furnished apartment in {{VILLE}} for assignments from 2 nights to several weeks.",
               "h1": "Business stay in {{VILLE}}", "sub": "Fibre wifi, desk and named invoice, with a rate that drops as the stay gets longer.",
               "hero": "chambre-bureau", "hero_alt": "Wooden desk by the window in the bedroom"},
    },
    "longue": {
        "fr": {"file": "location-meublee-longue-duree-{{VILLE_SLUG}}.html", "content": "longue", "crumb": "Un mois et plus",
               "title": "Location meublée 1 à 3 mois {{VILLE_A}} : tarif mensuel",
               "desc": "Appartement meublé {{VILLE_A}} pour un mois ou plus : {{PRIX_MOIS}} € par mois charges comprises, ménage intermédiaire, contrat adapté (bail mobilité).",
               "h1": "Location meublée d'un mois et plus {{VILLE_A}}", "sub": "Un tarif mensuel affiché, charges comprises.",
               "hero": "cuisine", "hero_alt": "Cuisine équipée avec grande table"},
        "en": {"file": "monthly-furnished-rental-{{VILLE_SLUG}}.html", "content": "longue", "crumb": "A month or more",
               "title": "Furnished rental, 1 to 3 months in {{VILLE}}: monthly rate",
               "desc": "Furnished apartment in {{VILLE}} for a month or more: €{{PRIX_MOIS}} per month, bills included, mid-stay clean, flexible contract (mobility lease).",
               "h1": "Furnished rental for a month or more in {{VILLE}}", "sub": "A monthly rate shown up front, bills included.",
               "hero": "cuisine", "hero_alt": "Equipped kitchen with a large table"},
    },
    "guide": {
        "fr": {"file": "guide-{{VILLE_SLUG}}.html", "content": "guide", "crumb": "Guide local",
               "title": "Que faire {{VILLE_A}} ? Le guide du propriétaire | {{NOM}}",
               "desc": "Un week-end {{VILLE_A}} jour par jour, musées, bonnes tables, meilleures périodes et excursions : le guide que le propriétaire remet à ses voyageurs.",
               "h1": "Que faire {{VILLE_A}} : le guide du propriétaire", "sub": "Ce qui vaut le détour, dans l'ordre où l'on peut le visiter depuis le quartier.",
               "hero": "village-crepuscule", "hero_alt": "Vue du quartier au coucher du soleil"},
        "en": {"file": "{{VILLE_SLUG}}-guide.html", "content": "guide", "crumb": "Local guide",
               "title": "What to do in {{VILLE}}? The owner's guide | {{NOM}}",
               "desc": "A weekend in {{VILLE}} day by day, museums, good tables, best times to visit and day trips: the guide the owner gives to guests.",
               "h1": "What to do in {{VILLE}}: the owner's guide", "sub": "What is worth the detour, in the order you can visit it from the neighbourhood.",
               "hero": "village-crepuscule", "hero_alt": "View of the neighbourhood at sunset"},
    },
    "mentions": {
        "fr": {"file": "mentions-legales.html", "content": "mentions", "crumb": "Mentions légales",
               "title": "Mentions légales | {{NOM}}", "desc": "Mentions légales du site {{NOM}}, location meublée {{VILLE_A}}.", "h1": "Mentions légales"},
        "en": {"file": "legal-notice.html", "content": "mentions", "crumb": "Legal notice",
               "title": "Legal notice | {{NOM}}", "desc": "Legal notice for {{NOM}}, furnished rental in {{VILLE}}.", "h1": "Legal notice"},
    },
    "conditions": {
        "fr": {"file": "conditions-de-location.html", "content": "conditions", "crumb": "Conditions de location",
               "title": "Conditions de location | {{NOM}}", "desc": "Réservation, caution, annulation, taxe de séjour et règles du logement : conditions de location de {{NOM}}.", "h1": "Conditions de location"},
        "en": {"file": "rental-terms.html", "content": "conditions", "crumb": "Rental terms",
               "title": "Rental terms | {{NOM}}", "desc": "Booking, deposit, cancellation, tourist tax and house rules: rental terms for {{NOM}}.", "h1": "Rental terms"},
    },
}

# fichiers dont le nom dépend de la config
for _k, _v in PAGES.items():
    for _l, _m in _v.items():
        for _c, _val in CONFIG.items():
            if isinstance(_val, str):
                _m["file"] = _m["file"].replace("{{" + _c + "}}", _val)

S = {
    "fr": {
        "og_locale": "fr_FR", "lang_name": "Français", "lang_label": "Langue",
        "skip": "Aller au contenu", "menu": "Menu", "nav_label": "Navigation principale", "brand_aria": "Le Pied-à-terre, accueil",
        "demo": "<b>Maquette de présentation.</b> Les textes, tarifs, avis et distances sont des exemples ; les photos viennent d'un autre logement.",
        "nav": [("Le logement", "sec", "logement"), ("Tarifs", "sec", "tarifs"), ("Quartier", "page", "quartier"), ("Séjour pro", "page", "pro"), ("Un mois et plus", "page", "longue"), ("Guide", "page", "guide")],
        "call": "Appeler", "dates": "Demander les dates",
        "crumbs": "Fil d'Ariane", "home_crumb": "Accueil",
        "aside_h": "Demandez vos dates", "aside_p": "Réponse du propriétaire sous 24 heures, avec le tarif exact de votre séjour.",
        "aside_cta": "Demander les disponibilités", "aside_more": "Autres pages",
        "foot_pages": "Le site", "foot_info": "Informations", "foot_follow": "Suivre", "foot_none": "Bientôt",
        "reg": "N° d'enregistrement", "foot_tag": "Location meublée en direct", "foot_tax": "Taxe de séjour en plus selon le barème de la commune.",
        "map_title": "Carte : emplacement de l'appartement", "map_big": "Agrandir la carte", "map_route": "Itinéraire",
        "stars": "5 sur 5",
        "home": {
            "hero_alt": "Salon de l'appartement avec canapé, bibliothèque et porte en bois ancienne",
            "h1": "Appartement meublé {{VILLE_A}}",
            "sub": "{{SURFACE}} m² en {{QUARTIER}}, loué directement par son propriétaire. De 2 nuits à 3 mois, sans frais de plateforme.",
            "chips_label": "Points forts",
            "chips": ["Wifi fibre", "Cuisine équipée", "Linge fourni", "Arrivée autonome", "{{COUCHAGES}} couchages", "Dès {{PRIX}} € la nuit"],
            "book_label": "Vérifier les disponibilités", "arr": "Arrivée", "dep": "Départ", "guests": "Voyageurs",
            "guest_one": "voyageur", "guest_many": "voyageurs", "cta": "Voir les disponibilités",
        },
        "biz_name": "{{NOM}} {{VILLE_A}}",
        "biz_desc": "Appartement meublé de {{SURFACE}} m² {{VILLE_A}}, quartier {{QUARTIER}}, loué en direct par le propriétaire.",
        "price_range": "À partir de {{PRIX}} € la nuit", "apt_name": "Appartement {{QUARTIER}}",
        "amenities": ["Wifi fibre", "Cuisine équipée", "Linge de lit et serviettes fournis", "Lave-linge", "Bureau", "Arrivée autonome"],
        "offer_short": "Séjour de 2 à 6 nuits", "offer_week": "Séjour de 7 à 27 nuits", "offer_month": "Séjour d'un mois et plus",
        "dist": [
            ("Métro Croix-Rousse (ligne C)", "4 min à pied"), ("Place de la Croix-Rousse", "5 min à pied"),
            ("Marché du boulevard de la Croix-Rousse", "6 min à pied"), ("Hôpital de la Croix-Rousse", "8 min à pied"),
            ("Mur des Canuts", "10 min à pied"), ("Gare de Lyon-Part-Dieu", "20 min en transports"),
            ("Place des Terreaux et Hôtel de Ville", "20 min à pied"), ("Gare de Lyon-Perrache", "25 min en transports"),
            ("Parc de la Tête d'Or", "25 min en transports"), ("Aéroport Lyon-Saint-Exupéry", "1 h en transports"),
            ("Parking public", "4 min à pied"),
        ],
        "reviews": [
            ("Camille R.", "Séjour de 5 nuits, octobre", "Appartement fidèle aux photos, très calme malgré le quartier vivant. Le bureau dans la chambre m'a permis de travailler sans problème toute la semaine."),
            ("Thomas et Léa", "Week-end, mars", "Arrivée autonome facile, et la liste d'adresses du propriétaire nous a menés dans un excellent bouchon. On reviendra."),
            ("Nadia B.", "Mission de 3 semaines", "Facture au nom de mon entreprise reçue le jour du départ, wifi stable pour mes visioconférences. Bien plus agréable qu'un hôtel."),
            ("Marc D.", "Séjour de 2 mois", "Charges comprises, ménage tous les quinze jours, aucune mauvaise surprise. Le marché au bas de la rue est un vrai plus."),
            ("Sophie et Julien", "Séjour en famille, août", "Cuisine bien équipée, linge de qualité. Le propriétaire a répondu à toutes nos questions le jour même."),
            ("Antoine G.", "Déplacement pro, 4 nuits", "Métro à quelques minutes, arrivée tardive sans souci. Je réserve en direct à chaque fois, c'est plus simple."),
        ],
        "faq": [
            ("Peut-on réserver sans passer par Airbnb ou Booking ?", "Oui. Les réservations se font directement avec le propriétaire, par le formulaire de ce site ou par téléphone. Il n'y a pas de frais de plateforme."),
            ("Quelle est la durée minimale de séjour ?", "Le séjour minimum est de 2 nuits. Les séjours d'un mois et plus sont possibles, avec un tarif mensuel affiché."),
            ("Comment venir de la gare {{VILLE_DE}} jusqu'à l'appartement ?", "{{TRAJET_GARE}}"),
            ("Où se garer près de l'appartement {{VILLE_A}} ?", "{{PARKING}}"),
            ("L'appartement convient-il à un séjour professionnel ?", "Oui. Le wifi fibre, un bureau dans la chambre et une facture nominative sur demande permettent de travailler et de faire rembourser un séjour d'affaires."),
            ("À quelle heure arrive-t-on et repart-on ?", "L'arrivée se fait à partir de 16 h, le départ avant 10 h 30. Une arrivée plus tôt ou plus tard est possible, à convenir avec le propriétaire."),
            ("Combien coûte un séjour d'un mois ?", "À partir de 28 nuits, le tarif est de {{PRIX_MOIS}} € par mois, charges comprises, avec un ménage intermédiaire."),
            ("Faut-il verser une caution, et peut-on annuler ?", "Une caution de {{CAUTION}} € est demandée à l'arrivée et restituée après le départ. L'acompte est remboursé en cas d'annulation plus de 30 jours avant l'arrivée."),
        ],
    },
    "en": {
        "og_locale": "en_GB", "lang_name": "English", "lang_label": "Language",
        "skip": "Skip to content", "menu": "Menu", "nav_label": "Main navigation", "brand_aria": "Le Pied-à-terre, home",
        "demo": "<b>Presentation mock-up.</b> Texts, rates, reviews and distances are examples; the photos come from a different property.",
        "nav": [("The apartment", "sec", "logement"), ("Rates", "sec", "tarifs"), ("Neighbourhood", "page", "quartier"), ("Business stay", "page", "pro"), ("A month or more", "page", "longue"), ("Guide", "page", "guide")],
        "call": "Call", "dates": "Check dates",
        "crumbs": "Breadcrumb", "home_crumb": "Home",
        "aside_h": "Ask for your dates", "aside_p": "The owner replies within 24 hours with the exact rate for your stay.",
        "aside_cta": "Check availability", "aside_more": "More pages",
        "foot_pages": "The site", "foot_info": "Information", "foot_follow": "Follow", "foot_none": "Coming soon",
        "reg": "Registration no.", "foot_tag": "Furnished rental, book direct", "foot_tax": "Tourist tax extra, per the local scale.",
        "map_title": "Map: location of the apartment", "map_big": "View larger map", "map_route": "Directions",
        "stars": "5 out of 5",
        "home": {
            "hero_alt": "Apartment living room with sofa, bookcase and an old wooden door",
            "h1": "Furnished apartment in {{VILLE}}",
            "sub": "{{SURFACE}} m² in {{QUARTIER}}, rented directly by its owner. From 2 nights to 3 months, with no platform fees.",
            "chips_label": "Highlights",
            "chips": ["Fibre wifi", "Equipped kitchen", "Linen included", "Self check-in", "Sleeps {{COUCHAGES}}", "From €{{PRIX}} a night"],
            "book_label": "Check availability", "arr": "Arrival", "dep": "Departure", "guests": "Guests",
            "guest_one": "guest", "guest_many": "guests", "cta": "Check availability",
        },
        "biz_name": "{{NOM}} in {{VILLE}}",
        "biz_desc": "Furnished {{SURFACE}} m² apartment in {{QUARTIER}}, {{VILLE}}, rented direct by the owner.",
        "price_range": "From €{{PRIX}} a night", "apt_name": "{{QUARTIER}} apartment",
        "amenities": ["Fibre wifi", "Equipped kitchen", "Bed linen and towels included", "Washing machine", "Desk", "Self check-in"],
        "offer_short": "Stay of 2 to 6 nights", "offer_week": "Stay of 7 to 27 nights", "offer_month": "Stay of a month or more",
        "dist": [
            ("Croix-Rousse metro (line C)", "4 min walk"), ("Place de la Croix-Rousse", "5 min walk"),
            ("Boulevard de la Croix-Rousse market", "6 min walk"), ("Croix-Rousse hospital", "8 min walk"),
            ("Mur des Canuts", "10 min walk"), ("Lyon Part-Dieu station", "20 min by transport"),
            ("Place des Terreaux and Hôtel de Ville", "20 min walk"), ("Lyon Perrache station", "25 min by transport"),
            ("Parc de la Tête d'Or", "25 min by transport"), ("Lyon-Saint-Exupéry airport", "1 h by transport"),
            ("Public car park", "4 min walk"),
        ],
        "reviews": [
            ("Camille R.", "5-night stay, October", "The apartment matches the photos and is very quiet despite the lively area. The desk in the bedroom let me work without any problem all week."),
            ("Thomas and Léa", "Weekend, March", "Easy self check-in, and the owner's list of addresses led us to an excellent bouchon. We will be back."),
            ("Nadia B.", "3-week assignment", "Invoice in my company's name received on departure day, stable wifi for my video calls. Much nicer than a hotel."),
            ("Marc D.", "2-month stay", "Bills included, cleaning every two weeks, no unpleasant surprise. The market at the bottom of the street is a real plus."),
            ("Sophie and Julien", "Family stay, August", "Well-equipped kitchen, good-quality linen. The owner answered all our questions the same day."),
            ("Antoine G.", "Business trip, 4 nights", "Metro a few minutes away, late arrival was no problem. I book direct every time, it is simpler."),
        ],
        "faq": [
            ("Can I book without Airbnb or Booking?", "Yes. Bookings are made directly with the owner, through the form on this site or by phone. There are no platform fees."),
            ("What is the minimum stay?", "The minimum stay is 2 nights. Stays of a month or more are possible, with a monthly rate shown up front."),
            ("How do I get from {{VILLE}} station to the apartment?", "{{TRAJET_GARE_EN}}"),
            ("Where can I park near the apartment in {{VILLE}}?", "{{PARKING_EN}}"),
            ("Is the apartment suitable for a business stay?", "Yes. Fibre wifi, a desk in the bedroom and a named invoice on request let you work and claim the stay back as a business expense."),
            ("What time is check-in and check-out?", "Check-in is from 4 pm and check-out before 10:30 am. Earlier or later times are possible, to be agreed with the owner."),
            ("How much does a one-month stay cost?", "From 28 nights the rate is €{{PRIX_MOIS}} per month, bills included, with a mid-stay clean."),
            ("Is there a deposit, and can I cancel?", "A deposit of €{{CAUTION}} is requested on arrival and refunded after departure. The booking deposit is refunded if you cancel more than 30 days before arrival."),
        ],
    },
}
