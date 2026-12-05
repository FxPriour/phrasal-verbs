# -*- coding: utf-8 -*-
"""Single source of truth for the phrasal-verbs lessons.
Markup in strings: **bold**, *italic*. French typography (espaces insécables)
is applied automatically by fr_typo() at the end of this file.
"""
import re

# ---------------------------------------------------------------------------
# LESSON 0 – GENERAL INTRODUCTION
# ---------------------------------------------------------------------------
INTRO = {
    "id": "00-intro",
    "num": "Leçon 0",
    "title": "Phrasal verbs – mode d'emploi",
    "subtitle": "Comprendre comment fonctionnent les verbes à particule avant de les apprendre un par un",
    "lead": [
        "Un **phrasal verb** (verbe à particule) associe un verbe – souvent très courant : *get, put, look, take, go, come* – à une ou deux **particules** (*up, down, out, off, on, over*…). Les anglophones les emploient en permanence, surtout à l'oral : impossible de comprendre une série, un match commenté ou une conversation sans eux.",
        "La difficulté : le sens de l'ensemble n'est pas toujours la somme des parties. *Give* = donner, *up* = vers le haut… mais **give up** = abandonner, renoncer !",
    ],
    "sections": [
        {
            "title": "1. Qu'est-ce qu'un phrasal verb ?",
            "blocks": [
                ("p", "Verbe + particule (adverbe ou préposition) qui forment **une seule unité de sens**. En français, on traduit très souvent par **un seul verbe** :"),
                ("table", ["Phrasal verb", "Traduction", "Exemple"], [
                    ["give up", "abandonner, renoncer", "*Don't **give up** – you're nearly there!*"],
                    ["find out", "découvrir, apprendre", "*I **found out** the truth yesterday.*"],
                    ["look after", "s'occuper de", "*She **looks after** her little brother.*"],
                    ["run out of", "manquer de, ne plus avoir de", "*We've **run out of** bread.*"],
                    ["turn down", "refuser ; baisser (le son)", "*He **turned down** the job offer.*"],
                ]),
            ],
        },
        {
            "title": "2. Trois degrés de sens",
            "blocks": [
                ("p", "Un même phrasal verb peut avoir plusieurs sens, plus ou moins faciles à deviner :"),
                ("table", ["Degré", "Le sens est…", "Exemples"], [
                    ["**Littéral**", "transparent : verbe + direction", "*She **got out of** the car.* (sortir de)\n*He **looked up** at the sky.* (lever les yeux)"],
                    ["**Aspectuel**", "le verbe garde son sens, la particule ajoute une nuance (achèvement, continuation…)", "*Eat **up** your vegetables!* (finis)\n*Carry **on**!* (continue)"],
                    ["**Idiomatique**", "imprévisible : il faut l'apprendre", "*It took him months to **get over** it.* (se remettre de)\n*Can you **look up** this word?* (chercher)"],
                ]),
                ("tip", "Astuce", "Face à un phrasal verb inconnu, demandez-vous d'abord si le sens littéral fonctionne. Si ce n'est pas le cas, c'est un sens idiomatique : regardez le contexte, puis le dictionnaire."),
            ],
        },
        {
            "title": "3. Le sens de base des particules",
            "blocks": [
                ("p", "Les particules ne sont pas choisies au hasard : chacune a un ou plusieurs **sens de base** qu'on retrouve d'un verbe à l'autre. Les connaître aide à deviner (et à retenir)."),
                ("table", ["Particule", "Idées principales", "Exemples"], [
                    ["**up**", "vers le haut ; augmentation ; achèvement (« complètement »)", "*stand up, turn up (the volume), eat up, tidy up*"],
                    ["**down**", "vers le bas ; diminution ; mise par écrit ; arrêt", "*sit down, slow down, write down, break down*"],
                    ["**out**", "vers l'extérieur ; disparition ; jusqu'au bout ; révélation", "*go out, run out of, sort out, find out*"],
                    ["**off**", "départ ; séparation ; arrêt, coupure", "*take off, get off, switch off, call off*"],
                    ["**on**", "contact ; continuation ; mise en marche", "*put on (a coat), carry on, turn on*"],
                    ["**in / into**", "entrée ; inclusion", "*come in, fill in (a form), get into*"],
                    ["**away**", "éloignement ; disparition progressive", "*go away, run away, fade away*"],
                    ["**back**", "retour ; en arrière", "*come back, give back, call back*"],
                    ["**over**", "par-dessus ; d'un bout à l'autre ; réexamen", "*get over, think over, take over*"],
                    ["**through**", "de part en part ; jusqu'au bout", "*go through, get through*"],
                    ["**around / round**", "en tous sens ; contourner", "*look around, get around*"],
                ]),
            ],
        },
        {
            "title": "4. Grammaire : quatre types de phrasal verbs",
            "blocks": [
                ("p", "C'est ici que se font la plupart des erreurs. Tout dépend de la présence d'un **complément d'objet** (COD) et de la nature de la particule."),
                ("table", ["Type", "Construction", "Exemples"], [
                    ["**A. Intransitif** (pas de COD)", "verbe + particule", "*I **get up** at 7.*\n*The car **broke down**.*"],
                    ["**B. Transitif séparable**", "le COD se place **après** la particule **ou entre** le verbe et la particule", "*Turn **off** the light.* = *Turn the light **off**.*"],
                    ["**C. Transitif inséparable**", "le COD se place **toujours après** la particule", "*She **looks after** the kids.*\n*He **got over** the flu.*"],
                    ["**D. À trois éléments**", "verbe + particule + préposition ; toujours inséparable", "*I **get on with** my sister.*\n*We've **run out of** milk.*"],
                ]),
                ("tip", "La règle d'or du pronom", "Avec un verbe **séparable** (type B), un **pronom** COD (*it, them, him, her, me*…) se place **obligatoirement entre le verbe et la particule** :\n*Turn **it** off.* ✔ – *Turn off it.* ✘\n*Pick **them** up.* ✔ – *Pick up them.* ✘\nAvec un verbe **inséparable** (types C et D), le pronom reste après : *Look after **them**.* ✔"),
                ("p", "**Comment savoir si un verbe est séparable ?** Le dictionnaire l'indique par la place de *sth / sb* : **pick sth up** (séparable) mais **look after sb** (inséparable). Pensez à toujours noter cette information dans votre carnet de vocabulaire."),
                ("tip", "Attention à « to »", "Dans plusieurs verbes à trois éléments, *to* est une **préposition**, pas la marque de l'infinitif : il est donc suivi d'un nom ou d'un verbe en **-ing**.\n*I'm looking forward to **seeing** you.* ✔ – *looking forward to see* ✘\n*Let's get down to **working**.*"),
            ],
        },
        {
            "title": "5. Prononciation : où est l'accent ?",
            "blocks": [
                ("p", "Dans un phrasal verb, la **particule** est généralement **accentuée** – c'est elle qui porte le sens. En revanche, une simple préposition n'est pas accentuée :"),
                ("examples", [
                    ("She gave **UP**. / Turn it **OFF**.", "La particule est accentuée."),
                    ("She **LOOKED** at him.", "*at* est une simple préposition : non accentuée."),
                ]),
                ("p", "Les **noms** formés à partir de phrasal verbs (souvent avec un trait d'union ou en un seul mot) sont accentués sur la **première syllabe** : *a **GET**away, a **BREAK**down, a **TAKE**-off, a **GET**-together*."),
            ],
        },
        {
            "title": "6. Registre : phrasal verb ou verbe « latin » ?",
            "blocks": [
                ("p", "Les phrasal verbs sont surtout **courants et informels**. Dans un écrit soutenu (essai, lettre officielle, copie de concours), on préfère souvent un verbe d'origine latine – qui ressemble d'ailleurs souvent au français. À l'oral, c'est l'inverse : le verbe latin peut sembler guindé."),
                ("table", ["Phrasal verb (courant)", "Verbe formel", "Traduction"], [
                    ["put off", "postpone", "reporter"],
                    ["find out", "discover", "découvrir"],
                    ["look into", "investigate", "examiner, enquêter sur"],
                    ["give up", "abandon / renounce", "abandonner, renoncer à"],
                    ["carry on", "continue", "continuer"],
                    ["turn down", "refuse / reject", "refuser, rejeter"],
                    ["set up", "establish", "créer, fonder"],
                    ["come back", "return", "revenir"],
                    ["go up", "increase / rise", "augmenter"],
                    ["get rid of", "eliminate / dispose of", "se débarrasser de"],
                ]),
            ],
        },
        {
            "title": "7. Comment les apprendre ?",
            "blocks": [
                ("list", [
                    "**Toujours en contexte** : apprenez une phrase-exemple, pas seulement « get over = se remettre de ».",
                    "**Par verbe** (*get, put, look*…) – c'est l'organisation de cette série de leçons – puis **par particule** pour repérer les points communs.",
                    "**Notez la construction** : *get over **sth***, *get **sth** across*, *get on **with sb***.",
                    "**Vérifiez le registre** : familier, britannique (UK), américain (US) ?",
                    "**Réemployez** : écrivez deux ou trois phrases sur votre propre vie avec chaque nouveau verbe.",
                    "**Dictionnaires conseillés** : Cambridge Dictionary, Oxford Learner's Dictionaries (en ligne et gratuits) ; WordReference pour la traduction.",
                ]),
            ],
        },
    ],
    "exercises": [
        {
            "id": "A", "type": "mcq",
            "title": "Littéral ou idiomatique ?",
            "instr": "Pour chaque phrase, indiquez si le phrasal verb en gras est employé dans son sens littéral (transparent) ou dans un sens idiomatique.",
            "items": [
                {"q": "Please **sit down** and open your books.", "options": ["sens littéral", "sens idiomatique"], "a": 0},
                {"q": "I **gave up** chocolate for a month.", "options": ["sens littéral", "sens idiomatique"], "a": 1},
                {"q": "She **looked up** at the stars.", "options": ["sens littéral", "sens idiomatique"], "a": 0},
                {"q": "Can you **look up** this word in the dictionary?", "options": ["sens littéral", "sens idiomatique"], "a": 1},
                {"q": "The children **ran out** of the classroom.", "options": ["sens littéral", "sens idiomatique"], "a": 0},
                {"q": "We've **run out** of milk.", "options": ["sens littéral", "sens idiomatique"], "a": 1},
                {"q": "He **took** the book **off** the shelf.", "options": ["sens littéral", "sens idiomatique"], "a": 0},
                {"q": "The plane **took off** on time.", "options": ["sens littéral", "sens idiomatique"], "a": 1},
            ],
        },
        {
            "id": "B", "type": "rewrite",
            "title": "Où placer le pronom ?",
            "instr": "Réécrivez chaque phrase en remplaçant le groupe en gras par un pronom (it, them, him, her). Attention : verbe séparable ou inséparable ?",
            "items": [
                {"q": "Turn off **the TV**.", "a": ["Turn it off."]},
                {"q": "Look after **your little sister**.", "a": ["Look after her."]},
                {"q": "She picked up **the keys**.", "a": ["She picked them up."]},
                {"q": "I came across **this old photo** in a drawer.", "a": ["I came across it in a drawer."]},
                {"q": "Can you fill in **the form**?", "a": ["Can you fill it in?"]},
                {"q": "We're looking forward to **the holidays**.", "a": ["We're looking forward to them.", "We are looking forward to them."]},
                {"q": "He put on **his jacket**.", "a": ["He put it on."]},
                {"q": "I ran into **Mr Smith** at the station.", "a": ["I ran into him at the station."]},
            ],
        },
        {
            "id": "C", "type": "gap",
            "title": "Du formel au courant",
            "instr": "Remplacez le verbe formel entre parenthèses par un phrasal verb de la liste, à la forme qui convient.",
            "bank": ["put off", "find out", "give up", "look into", "carry on", "turn down", "set up", "come back"],
            "items": [
                {"q": "The match was ____ because of the rain. (postponed)", "a": ["put off"]},
                {"q": "The police are ____ the theft. (investigating)", "a": ["looking into"]},
                {"q": "She ____ the truth last night. (discovered)", "a": ["found out"]},
                {"q": "Don't ____ your dreams! (abandon)", "a": ["give up"]},
                {"q": "Please ____ working while I'm away. (continue)", "a": ["carry on"]},
                {"q": "He ____ the job offer. (refused)", "a": ["turned down"]},
                {"q": "They ____ a new company in 2024. (established)", "a": ["set up"]},
                {"q": "When will you ____ from London? (return)", "a": ["come back"]},
            ],
        },
        {
            "id": "D", "type": "match",
            "title": "Le sens des particules",
            "instr": "Associez chaque particule à l'idée qu'elle exprime dans les exemples.",
            "items": [
                {"left": "up (*eat up, tidy up*)", "right": "achèvement : « complètement »"},
                {"left": "down (*write down, note down*)", "right": "mise par écrit"},
                {"left": "out (*go out, get out*)", "right": "vers l'extérieur"},
                {"left": "off (*switch off, turn off*)", "right": "arrêt, coupure"},
                {"left": "on (*carry on, go on*)", "right": "continuation"},
                {"left": "back (*come back, give back*)", "right": "retour"},
                {"left": "away (*run away, go away*)", "right": "éloignement"},
                {"left": "over (*think over, read over*)", "right": "réexamen, d'un bout à l'autre"},
            ],
            "order": [3, 6, 0, 7, 2, 5, 1, 4],
        },
    ],
    "quizlet": [
        {"name": "Phrasal verbs 0 – formel ↔ courant", "cards": [
            ("put off", "postpone – reporter"),
            ("find out", "discover – découvrir"),
            ("look into", "investigate – examiner, enquêter sur"),
            ("give up", "abandon – abandonner, renoncer à"),
            ("carry on", "continue – continuer"),
            ("turn down", "refuse, reject – refuser"),
            ("set up", "establish – créer, fonder"),
            ("come back", "return – revenir"),
            ("go up", "increase, rise – augmenter"),
            ("get rid of", "eliminate, dispose of – se débarrasser de"),
            ("look after", "take care of – s'occuper de"),
            ("run out of", "have no more – manquer de"),
            ("look forward to + V-ing", "attendre avec impatience"),
            ("come across sth", "trouver par hasard"),
            ("run into sb", "tomber sur quelqu'un"),
            ("fill in (a form)", "remplir (un formulaire)"),
        ]},
    ],
}

# ---------------------------------------------------------------------------
# LESSON 1 – GET
# ---------------------------------------------------------------------------
# Each meaning: q = Quizlet front / short cue, tr = French translation,
# tag = register label (optional), expl = French explanation (optional),
# ex = list of (English, French) examples.
GET_VERBS = [
    {
        "head": "get across", "pattern": "get sth across · get across (sth)", "type": "B",
        "meanings": [
            {"q": "get sth across (an idea)", "tr": "faire passer, faire comprendre (une idée, un message)",
             "ex": [("The teacher used pictures to **get** her point **across**.", "La professeure s'est servie d'images pour faire passer son message."),
                    ("I'm not sure the main idea **got across**.", "Je ne suis pas sûr que l'idée principale soit passée.")]},
            {"q": "get across (a river, a road)", "tr": "traverser (sens littéral)",
             "ex": [("How did they **get across** the river?", "Comment ont-ils traversé la rivière ?")]},
        ],
        "note": "Le premier sens s'emploie surtout avec *point, message, idea* : **get your point across**.",
    },
    {
        "head": "get along", "pattern": "get along (with sb)", "type": "A / D",
        "meanings": [
            {"q": "get along (with sb)", "tr": "bien s'entendre (avec qqn)",
             "ex": [("My brother and I **get along** really well.", "Mon frère et moi, on s'entend très bien."),
                    ("Do you **get along with** your new roommate?", "Tu t'entends bien avec ta nouvelle colocataire ?")]},
            {"q": "get along (in a new situation)", "tr": "se débrouiller, s'en sortir",
             "ex": [("How are you **getting along** in your new school?", "Comment ça se passe dans ton nouveau lycée ?")]},
            {"q": "I must be getting along", "tr": "il faut que j'y aille", "tag": "vieilli",
             "ex": [("It's late – I must be **getting along**.", "Il est tard, il faut que j'y aille.")]},
        ],
        "note": "Les Britanniques disent plus volontiers **get on (with)** ; *get along (with)* est plus fréquent en anglais américain, mais compris partout.",
    },
    {
        "head": "get around", "pattern": "get around · get around sth · get around to (doing) sth", "type": "A / C / D",
        "meanings": [
            {"q": "get around (a city)", "tr": "se déplacer, circuler ; voyager beaucoup",
             "ex": [("It's easy to **get around** London by bus.", "Il est facile de se déplacer dans Londres en bus."),
                    ("She **gets around** a lot for her job.", "Elle voyage beaucoup pour son travail.")]},
            {"q": "news gets around", "tr": "se répandre (nouvelle, rumeur)",
             "ex": [("News of the transfer **got around** quickly.", "La nouvelle du transfert s'est vite répandue.")]},
            {"q": "get around a rule / a problem", "tr": "contourner (une règle, une difficulté)",
             "ex": [("They found a way to **get around** the ban.", "Ils ont trouvé un moyen de contourner l'interdiction.")]},
            {"q": "get around to (doing) sth", "tr": "trouver le temps de (faire qqch), finir par s'y mettre",
             "ex": [("I finally **got around to** tidying my room.", "J'ai enfin trouvé le temps de ranger ma chambre.")]},
            {"q": "get around sb", "tr": "embobiner, amadouer qqn", "tag": "familier",
             "ex": [("He always knows how to **get around** his grandmother.", "Il sait toujours comment embobiner sa grand-mère.")]},
        ],
        "note": "En anglais britannique, on dit aussi **get round** dans tous ces sens. Après *get around to*, le verbe est en **-ing** (*to* = préposition).",
    },
    {
        "head": "get at", "pattern": "get at sth / sb", "type": "C",
        "meanings": [
            {"q": "What are you getting at?", "tr": "vouloir dire, insinuer : « Où veux-tu en venir ? »",
             "ex": [("What exactly are you **getting at**?", "Où veux-tu en venir, exactement ?")]},
            {"q": "get at sb (criticise)", "tr": "s'en prendre à qqn, critiquer sans arrêt", "tag": "familier, UK",
             "ex": [("Stop **getting at** me – I'm doing my best!", "Arrête de t'en prendre à moi, je fais de mon mieux !")]},
            {"q": "get at sth (reach)", "tr": "atteindre, accéder à",
             "ex": [("The biscuits are on the top shelf so the kids can't **get at** them.", "Les biscuits sont sur l'étagère du haut pour que les enfants ne puissent pas les atteindre.")]},
            {"q": "sth is getting at sb", "tr": "tracasser, travailler qqn", "tag": "familier",
             "ex": [("Something has been **getting at** him all week.", "Quelque chose le tracasse depuis une semaine.")]},
        ],
        "note": "Dans les sens « insinuer » et « critiquer », on emploie presque toujours la forme **be + V-ing** : *What are you getting at?*",
    },
    {
        "head": "get away", "pattern": "get away (from sb / sth)", "type": "A",
        "meanings": [
            {"q": "get away (escape)", "tr": "s'échapper, s'enfuir",
             "ex": [("The thief **got away** on a scooter.", "Le voleur s'est enfui en scooter.")]},
            {"q": "get away (on holiday)", "tr": "partir (en vacances), s'évader",
             "ex": [("We're hoping to **get away** for a few days at Easter.", "On espère partir quelques jours à Pâques.")]},
            {"q": "get away (from work)", "tr": "se libérer, réussir à partir",
             "ex": [("I couldn't **get away** from the office before eight.", "Je n'ai pas pu quitter le bureau avant huit heures.")]},
            {"q": "Get away!", "tr": "Sans blague ! Pas possible !", "tag": "familier, UK",
             "ex": [("“I've won the lottery!” “**Get away!**”", "« J'ai gagné au loto ! – Sans blague ! »")]},
        ],
        "also": "**a getaway** (nom) : une escapade, un court séjour – *a weekend getaway* ; **a getaway car** : la voiture des fuyards.",
    },
    {
        "head": "get away with", "pattern": "get away with sth", "type": "D",
        "meanings": [
            {"q": "get away with sth (wrong)", "tr": "s'en tirer, ne pas être puni pour qqch",
             "ex": [("He cheated in the test and **got away with** it.", "Il a triché au contrôle et il ne s'est pas fait prendre."),
                    ("She lets her kids **get away with** murder.", "Elle laisse ses enfants faire absolument tout ce qu'ils veulent.")]},
            {"q": "get away with (doing) sth (less)", "tr": "s'en sortir avec (une solution minimale), se contenter de",
             "ex": [("You could probably **get away with** one coat of paint.", "Tu pourrais sans doute te contenter d'une seule couche de peinture.")]},
        ],
        "note": "**get away with murder** (expression imagée) : faire tout ce qu'on veut en toute impunité.",
    },
    {
        "head": "get by", "pattern": "get by (on / in / with sth) · get by sb", "type": "A",
        "meanings": [
            {"q": "get by (on little money)", "tr": "s'en sortir, joindre les deux bouts",
             "ex": [("They **get by** on one salary.", "Ils s'en sortent avec un seul salaire.")]},
            {"q": "get by (in a language)", "tr": "se débrouiller (avec le minimum)",
             "ex": [("I can **get by** in Spanish, but I'm not fluent.", "Je me débrouille en espagnol, mais je ne le parle pas couramment.")]},
            {"q": "get by (sb in a narrow space)", "tr": "passer (dans un espace étroit)",
             "ex": [("Excuse me, could I **get by**?", "Pardon, je peux passer ?")]},
        ],
    },
    {
        "head": "get down", "pattern": "get down · get sb down · get sth down", "type": "A / B",
        "meanings": [
            {"q": "get sb down", "tr": "déprimer, abattre qqn",
             "ex": [("This rainy weather is really **getting** me **down**.", "Ce temps pluvieux me déprime vraiment.")]},
            {"q": "get down (from a tree, a chair)", "tr": "descendre ; se baisser",
             "ex": [("**Get down** from that tree!", "Descends de cet arbre !"),
                    ("**Get down!** Someone's shooting!", "Baissez-vous ! Quelqu'un tire !")]},
            {"q": "get sth down (swallow)", "tr": "avaler (avec difficulté)",
             "ex": [("The medicine tasted awful, but I **got** it **down**.", "Le médicament avait un goût affreux, mais je l'ai avalé.")]},
            {"q": "get sth down (on paper)", "tr": "noter, prendre en note",
             "ex": [("Did you **get down** everything he said?", "Tu as noté tout ce qu'il a dit ?")]},
            {"q": "get down (on the dance floor)", "tr": "faire la fête, se lâcher (en dansant)", "tag": "argot",
             "ex": [("Everybody **got down** when the DJ played that song.", "Tout le monde s'est lâché quand le DJ a passé cette chanson.")]},
        ],
    },
    {
        "head": "get down to", "pattern": "get down to sth / V-ing", "type": "D",
        "meanings": [
            {"q": "get down to (work / business)", "tr": "s'atteler sérieusement à, se mettre (enfin) à",
             "ex": [("Right, let's **get down to** business.", "Bon, passons aux choses sérieuses."),
                    ("I really must **get down to** revising for the bac.", "Il faut vraiment que je me mette à réviser le bac.")]},
        ],
        "note": "Souvent pour une tâche qu'on repoussait. *To* est une préposition : **get down to + V-ing**.",
    },
    {
        "head": "get off", "pattern": "get off (sth) · get sb off · get off on / with", "type": "A / C / B / D",
        "meanings": [
            {"q": "get off (a bus, a train, a bike)", "tr": "descendre (d'un bus, d'un train, d'un vélo…)",
             "ex": [("**Get off** at the next stop.", "Descends au prochain arrêt.")]},
            {"q": "get off (work)", "tr": "finir (le travail), sortir du travail",
             "ex": [("What time do you **get off** work?", "À quelle heure tu finis le travail ?")]},
            {"q": "get off (with a fine)", "tr": "s'en tirer (avec une peine légère) ; être acquitté",
             "ex": [("He **got off** with a fine.", "Il s'en est tiré avec une amende."),
                    ("Her lawyer **got** her **off**.", "Son avocat l'a fait acquitter.")]},
            {"q": "get off (to a good start)", "tr": "partir, se mettre en route ; démarrer",
             "ex": [("We need to **get off** early tomorrow.", "On doit partir tôt demain."),
                    ("The team **got off** to a great start.", "L'équipe a pris un excellent départ.")]},
            {"q": "Get off (me)! / get off your phone", "tr": "Lâche-moi ! ; lâcher, arrêter d'utiliser",
             "ex": [("**Get off** me!", "Lâche-moi !"),
                    ("**Get off** your phone and help me!", "Lâche ton téléphone et viens m'aider !")]},
            {"q": "get off on sth", "tr": "prendre son pied à, adorer (faire qqch)", "tag": "familier",
             "ex": [("He **gets off on** driving fast.", "Il prend son pied à conduire vite.")]},
            {"q": "get off with sb", "tr": "emballer qqn, sortir avec qqn (s'embrasser)", "tag": "familier, UK",
             "ex": [("Did he **get off with** anyone at the party?", "Il a emballé quelqu'un à la soirée ?")]},
        ],
        "note": "Les deux derniers sens sont familiers, voire un peu crus : à comprendre, mais à éviter en classe ou à l'écrit !",
    },
    {
        "head": "get on", "pattern": "get on (sth) · get on (with sb) · be getting on", "type": "A / C",
        "meanings": [
            {"q": "get on (a bus, a train, a plane)", "tr": "monter (dans un bus, un train, un avion ; sur un vélo)",
             "ex": [("We **got on** the train in Lyon.", "Nous sommes montés dans le train à Lyon.")]},
            {"q": "get on (with sb)", "tr": "bien s'entendre (avec qqn)", "tag": "UK",
             "ex": [("I **get on** well with my teammates.", "Je m'entends bien avec mes coéquipiers.")]},
            {"q": "How are you getting on?", "tr": "avancer, progresser ; se débrouiller",
             "ex": [("How are you **getting on** with your project?", "Où en es-tu de ton projet ?"),
                    ("How did you **get on** at the interview?", "Comment s'est passé ton entretien ?")]},
            {"q": "get on (in life)", "tr": "réussir (dans la vie)",
             "ex": [("If you want to **get on** in life, you have to work hard.", "Si tu veux réussir dans la vie, il faut travailler dur.")]},
            {"q": "be getting on (age)", "tr": "se faire vieux, prendre de l'âge",
             "ex": [("My grandad is **getting on** a bit now.", "Mon grand-père commence à se faire vieux.")]},
            {"q": "it's getting on (time)", "tr": "il se fait tard",
             "ex": [("It's **getting on** – we should go home.", "Il se fait tard, on devrait rentrer.")]},
            {"q": "be getting on for (an age, a time)", "tr": "approcher de, friser",
             "ex": [("She must be **getting on for** seventy.", "Elle doit friser les soixante-dix ans."),
                    ("It's **getting on for** midnight.", "Il est presque minuit.")]},
        ],
    },
    {
        "head": "get on with", "pattern": "get on with sth / sb", "type": "D",
        "meanings": [
            {"q": "get on with (your work)", "tr": "continuer, se remettre à (une tâche)",
             "ex": [("Stop chatting and **get on with** your work!", "Arrêtez de bavarder et remettez-vous au travail !")]},
            {"q": "Get on with it!", "tr": "Dépêche-toi ! Vas-y ! Accouche !", "tag": "familier",
             "ex": [("Come on, **get on with** it – we haven't got all day!", "Allez, dépêche-toi, on n'a pas toute la journée !")]},
            {"q": "get on with your life", "tr": "passer à autre chose, tourner la page",
             "ex": [("It's time to forget about him and **get on with** your life.", "Il est temps de l'oublier et de tourner la page.")]},
            {"q": "get on with sb", "tr": "s'entendre avec qqn (voir *get on*)", "tag": "UK",
             "ex": [("Does Gabin **get on with** his sister?", "Est-ce que Gabin s'entend bien avec sa sœur ?")]},
        ],
    },
    {
        "head": "get out", "pattern": "get out · get sth out", "type": "A / B",
        "meanings": [
            {"q": "get out (leave)", "tr": "sortir, partir",
             "ex": [("**Get out** of my room!", "Sors de ma chambre !")]},
            {"q": "a secret gets out", "tr": "s'ébruiter, se savoir",
             "ex": [("Somehow the secret **got out**.", "Le secret s'est ébruité, on ne sait comment.")]},
            {"q": "get out (more)", "tr": "sortir (se changer les idées) ; aller (à la campagne…)",
             "ex": [("You should **get out** more!", "Tu devrais sortir plus !"),
                    ("We love to **get out** into the countryside at weekends.", "Nous adorons aller à la campagne le week-end.")]},
            {"q": "get sth out", "tr": "sortir qqch ; faire partir (une tache)",
             "ex": [("**Get** your books **out**, please.", "Sortez vos livres, s'il vous plaît."),
                    ("I can't **get** this stain **out**.", "Je n'arrive pas à faire partir cette tache.")]},
            {"q": "Get out (of here)!", "tr": "Sans blague ! N'importe quoi !", "tag": "familier, US",
             "ex": [("“I'm going to Japan with the team.” “**Get out of here!**”", "« Je pars au Japon avec l'équipe. – Sans blague ! »")]},
        ],
    },
    {
        "head": "get out of", "pattern": "get out of sth / V-ing · get sth out of sb / sth", "type": "D",
        "meanings": [
            {"q": "get out of (doing) sth (a duty)", "tr": "échapper à, se dispenser de (une corvée, une obligation)",
             "ex": [("He always tries to **get out of** doing the dishes.", "Il essaie toujours d'échapper à la vaisselle.")]},
            {"q": "get out of (a place, a car)", "tr": "sortir de ; descendre de (voiture)",
             "ex": [("**Get out of** the way!", "Pousse-toi ! / Écarte-toi !"),
                    ("She **got out of** the car.", "Elle est descendue de la voiture.")]},
            {"q": "get out of (a habit)", "tr": "perdre (l'habitude de) ; arrêter (une activité)",
             "ex": [("I've **got out of** the habit of running.", "J'ai perdu l'habitude de courir.")]},
            {"q": "get sth out of sth / sb", "tr": "retirer (un bénéfice) de ; soutirer (une info) à qqn",
             "ex": [("What did you **get out of** the course?", "Qu'est-ce que tu as retiré de ce cours ?"),
                    ("The police couldn't **get** anything **out of** him.", "La police n'a rien pu lui soutirer.")]},
        ],
    },
    {
        "head": "get over", "pattern": "get over sth / sb · get sth over with", "type": "C",
        "meanings": [
            {"q": "get over (an illness, a breakup)", "tr": "se remettre de (une maladie, une rupture, un choc)",
             "ex": [("It took her months to **get over** the breakup.", "Il lui a fallu des mois pour se remettre de la rupture.")]},
            {"q": "get over (a fear, shyness)", "tr": "surmonter (une peur, la timidité, un problème)",
             "ex": [("He finally **got over** his fear of flying.", "Il a enfin surmonté sa peur de l'avion.")]},
            {"q": "I can't get over (how / that…)", "tr": "ne pas en revenir",
             "ex": [("I can't **get over** how much you've grown!", "Je n'en reviens pas de ce que tu as grandi !")]},
            {"q": "Get over it! / Get over yourself!", "tr": "Passe à autre chose ! / Arrête de te prendre pour le centre du monde !", "tag": "familier",
             "ex": [("You lost one match – **get over** it!", "Tu as perdu un match, passe à autre chose !")]},
            {"q": "get sth over with", "tr": "en finir avec (une chose désagréable)",
             "ex": [("Let's **get** this exam **over with**.", "Finissons-en avec cet examen.")]},
        ],
        "note": "Attention : *get over* est **inséparable** (*get over it*), mais *get sth over with* place le COD au milieu (*get it over with*).",
    },
    {
        "head": "get rid of", "pattern": "get rid of sth / sb", "type": "D",
        "meanings": [
            {"q": "get rid of (old things)", "tr": "se débarrasser de, jeter",
             "ex": [("I **got rid of** all my old toys.", "Je me suis débarrassé de tous mes vieux jouets.")]},
            {"q": "get rid of (a cold, a problem, a person)", "tr": "se débarrasser de (un rhume, un problème, une personne)",
             "ex": [("I can't **get rid of** this cold.", "Je n'arrive pas à me débarrasser de ce rhume."),
                    ("How can we **get rid of** him?", "Comment se débarrasser de lui ?")]},
        ],
        "note": "Expression figée : *rid* ne change jamais. On trouve aussi **be rid of** (être débarrassé de) : *I'm glad to be rid of it*.",
    },
    {
        "head": "get through to", "pattern": "get through to sb / sth", "type": "D",
        "meanings": [
            {"q": "get through to sb (on the phone)", "tr": "joindre qqn (au téléphone), obtenir la communication",
             "ex": [("I called the bank but I couldn't **get through to** anyone.", "J'ai appelé la banque mais je n'ai réussi à joindre personne.")]},
            {"q": "get through to sb (be understood)", "tr": "se faire comprendre de qqn, toucher qqn",
             "ex": [("I just can't **get through to** him – he never listens.", "Je n'arrive pas à me faire comprendre de lui, il n'écoute jamais.")]},
            {"q": "get through to (the final)", "tr": "se qualifier pour (une finale, le tour suivant)",
             "ex": [("PSG **got through to** the final.", "Le PSG s'est qualifié pour la finale.")]},
        ],
        "note": "Sans *to*, **get through (sth)** signifie : réussir (un examen), traverser (une période difficile), venir à bout de : *She got through her exams. – We'll get through this together.*",
    },
    {
        "head": "get up", "pattern": "get up · get sb up · get up sth", "type": "A / B / C",
        "meanings": [
            {"q": "get up (out of bed)", "tr": "se lever (du lit)",
             "ex": [("I **get up** at 6.30 on weekdays.", "Je me lève à 6 h 30 en semaine.")]},
            {"q": "get up (stand up)", "tr": "se lever (se mettre debout)",
             "ex": [("Everyone **got up** when the judge came in.", "Tout le monde s'est levé quand le juge est entré.")]},
            {"q": "get up (a hill, a ladder)", "tr": "monter, gravir",
             "ex": [("We **got up** the hill just before sunset.", "Nous sommes arrivés en haut de la colline juste avant le coucher du soleil.")]},
            {"q": "get sb up", "tr": "faire lever qqn, réveiller qqn",
             "ex": [("Can you **get** me **up** at seven?", "Tu peux me réveiller à sept heures ?")]},
            {"q": "the wind gets up", "tr": "se lever (vent, mer)",
             "ex": [("The wind **got up** in the afternoon.", "Le vent s'est levé dans l'après-midi.")]},
        ],
        "note": "Ne confondez pas **wake up** (se réveiller, ouvrir les yeux) et **get up** (sortir du lit) : *I woke up at 7 but didn't get up until 8.*",
        "also": "**a get-up** (nom, familier) : un accoutrement, une tenue (souvent bizarre) – *What's that get-up?* C'est quoi, cet accoutrement ?",
    },
    {
        "head": "get up to", "pattern": "get up to sth", "type": "D",
        "meanings": [
            {"q": "get up to (mischief)", "tr": "fabriquer, faire (souvent des bêtises)",
             "ex": [("The kids are very quiet – I wonder what they're **getting up to**.", "Les enfants sont bien calmes, je me demande ce qu'ils fabriquent."),
                    ("What did you **get up to** at the weekend?", "Qu'est-ce que tu as fait ce week-end ?")]},
            {"q": "get up to (page 45)", "tr": "arriver à, atteindre (un point, une page)",
             "ex": [("We **got up to** page 45 last lesson.", "On s'est arrêtés à la page 45 au dernier cours.")]},
        ],
    },
]

GET_BONUS = [
    ("get back", "rentrer, revenir ; **get sth back** : récupérer", "*What time did you get back? – I want my money back.*"),
    ("get back to sb", "recontacter qqn, revenir vers qqn", "*I'll get back to you tomorrow.*"),
    ("get in / get into", "monter (en voiture), entrer ; être admis ; se mettre à aimer", "*She got into Sciences Po. – I've got into jazz lately.*"),
    ("get through (sth)", "réussir (un examen) ; traverser (une épreuve)", "*We'll get through this.*"),
    ("get together", "se réunir, se retrouver ; **a get-together** : une petite fête", "*Let's get together after the match.*"),
    ("get ahead / get behind", "réussir, prendre de l'avance / prendre du retard", "*I got behind with my homework.*"),
]

GET = {
    "id": "01-get",
    "num": "Leçon 1",
    "title": "Phrasal verbs with GET",
    "subtitle": "19 phrasal verbs avec get – sens, traductions, exemples et exercices",
    "lead": [
        "**Get** est sans doute le verbe le plus polyvalent de l'anglais. Seul, il peut signifier *obtenir, recevoir, devenir, arriver, aller chercher, comprendre*… (*I got a new phone. – It's getting cold. – We got home at ten. – Do you get it?*)",
        "Associé à une particule, il forme des dizaines de phrasal verbs. Voici les 19 plus utiles, avec **tous leurs sens courants**. Les sens familiers, argotiques ou régionaux sont signalés par une étiquette.",
    ],
    "legend": [
        ("A", "intransitif (pas de COD)"),
        ("B", "séparable : *get it across*"),
        ("C", "inséparable : *get over it*"),
        ("D", "à trois éléments, inséparable : *get on with it*"),
    ],
    "verbs": GET_VERBS,
    "boxes": [
        {"title": "Transports : get on / off ou get in / out of ?",
         "text": "**get on / get off** : bus, train, avion, bateau, vélo, moto, cheval – on peut s'y tenir debout ou on est *dessus*.\n**get in(to) / get out of** : voiture, taxi, petit bateau, ascenseur – on y entre en se baissant.\n*She got on the bus.* – *She got into the taxi.* – *He got off his bike.* – *He got out of the car.*"},
        {"title": "Anglais britannique ou américain ?",
         "text": "**UK** : *get on (with sb)*, *get round*, *Get away!* (= Sans blague !)\n**US** : *get along (with sb)*, *get around*, *Get out (of here)!* (= Sans blague !)\nDans les deux cas, les deux formes sont comprises partout."},
    ],
    "bonus": GET_BONUS,
    "exercises": [
        {
            "id": "A", "type": "mcq",
            "title": "Choisissez le bon phrasal verb",
            "instr": "Choisissez la réponse qui convient.",
            "items": [
                {"q": "I can't ____ how tall you've grown!", "options": ["get over", "get across", "get by"], "a": 0},
                {"q": "Hurry up and ____ the bus, or it'll leave without you!", "options": ["get in", "get on", "get up"], "a": 1},
                {"q": "He broke the window, but he ____ it because nobody saw him.", "options": ["got away with", "got out of", "got down to"], "a": 0},
                {"q": "Right, enough chatting – let's ____ business.", "options": ["get down to", "get around to", "get up to"], "a": 0},
                {"q": "I can ____ in Italian, but I'm far from fluent.", "options": ["get by", "get along", "get through"], "a": 0},
                {"q": "We should ____ all these old magazines.", "options": ["get out of", "get rid of", "get away from"], "a": 1},
                {"q": "What did you ____ last weekend?", "options": ["get up to", "get at", "get over"], "a": 0},
                {"q": "My grandparents are ____ a bit, but they still play tennis.", "options": ["getting on", "getting off", "getting by"], "a": 0},
                {"q": "I phoned the school three times, but I couldn't ____.", "options": ["get through", "get across", "get around"], "a": 0},
                {"q": "Stop ____ me! I've apologised three times already.", "options": ["getting at", "getting by", "getting up"], "a": 0},
            ],
        },
        {
            "id": "B", "type": "match",
            "title": "Associez",
            "instr": "Associez chaque phrasal verb à sa traduction.",
            "items": [
                {"left": "get across (an idea)", "right": "faire passer (une idée)"},
                {"left": "get along with sb", "right": "bien s'entendre avec qqn"},
                {"left": "get around to (doing) sth", "right": "trouver le temps de (faire) qqch"},
                {"left": "get away", "right": "s'échapper ; partir en vacances"},
                {"left": "get by", "right": "se débrouiller, s'en sortir"},
                {"left": "get sb down", "right": "déprimer qqn"},
                {"left": "get off (the train)", "right": "descendre (du train)"},
                {"left": "get out of (doing) sth", "right": "échapper à (une corvée)"},
                {"left": "get over sth", "right": "se remettre de qqch"},
                {"left": "get up to sth", "right": "fabriquer (des bêtises)"},
            ],
            "order": [5, 8, 2, 0, 9, 4, 1, 7, 3, 6],
        },
        {
            "id": "C", "type": "gap",
            "title": "Complétez",
            "instr": "Complétez avec un phrasal verb de la liste, à la forme qui convient (temps, -ing…). Chaque verbe ne sert qu'une fois.",
            "bank": ["get across", "get along", "get around", "get away", "get down to", "get off", "get on with", "get out", "get rid of", "get through to"],
            "items": [
                {"q": "Gaston's team ____ the semi-final last Sunday.", "a": ["got through to"]},
                {"q": "The rumour that the coach was leaving soon ____ the whole school.", "a": ["got around"]},
                {"q": "Stop chatting and ____ your homework!", "a": ["get on with"]},
                {"q": "We need to ____ these old boxes before we move.", "a": ["get rid of"]},
                {"q": "I didn't ____ the bus at the right stop, so I was late.", "a": ["get off"]},
                {"q": "The secret ____ and soon everybody knew.", "a": ["got out"]},
                {"q": "The bank robbers ____ in a stolen car.", "a": ["got away"]},
                {"q": "Using pictures is a good way to ____ a message.", "a": ["get across"]},
                {"q": "Gabin and his sister ____ really well – they never argue.", "a": ["get along"]},
                {"q": "Let's ____ work – the exam is in two days!", "a": ["get down to"]},
            ],
        },
        {
            "id": "D", "type": "rewrite",
            "title": "Séparable ou inséparable ?",
            "instr": "Réécrivez chaque phrase en remplaçant le groupe en gras par un pronom (it, them, him, her). Attention à sa place !",
            "items": [
                {"q": "She finally got over **the breakup**.", "a": ["She finally got over it."]},
                {"q": "We must get rid of **these old shoes**.", "a": ["We must get rid of them."]},
                {"q": "This weather really gets **my dad** down.", "a": ["This weather really gets him down."]},
                {"q": "He couldn't get **his message** across.", "a": ["He couldn't get it across.", "He could not get it across."]},
                {"q": "Let's get **the test** over with.", "a": ["Let's get it over with.", "Let us get it over with."]},
                {"q": "I can't get through to **my parents**.", "a": ["I can't get through to them.", "I cannot get through to them."]},
            ],
        },
        {
            "id": "E", "type": "gap",
            "title": "Transports",
            "instr": "Complétez avec get on, get off, get in(to) ou get out of, à la forme qui convient.",
            "items": [
                {"q": "Quick, ____ the taxi – we're late!", "a": ["get in", "get into"]},
                {"q": "You have to ____ the train at Gare de Lyon.", "a": ["get off"]},
                {"q": "She ____ her bike and started pedalling.", "a": ["got on"]},
                {"q": "He ____ the car and slammed the door.", "a": ["got out of"]},
                {"q": "Don't ____ the bus without a ticket!", "a": ["get on"]},
                {"q": "We ____ the plane in Dublin and took a taxi to the hotel.", "a": ["got off"]},
            ],
        },
        {
            "id": "F", "type": "translate",
            "title": "Traduisez",
            "instr": "Traduisez en anglais en employant un phrasal verb avec get. Comparez ensuite avec le corrigé (d'autres réponses sont parfois possibles).",
            "items": [
                {"q": "Je m'entends bien avec mon prof d'anglais.", "a": ["I get on (well) with my English teacher.", "I get along (well) with my English teacher."]},
                {"q": "Il ne s'est jamais remis de cette défaite.", "a": ["He never got over that defeat."]},
                {"q": "Il faut que je me mette sérieusement à réviser.", "a": ["I need to get down to revising.", "I must get down to revising."]},
                {"q": "Ils ont triché et ils ne se sont pas fait prendre.", "a": ["They cheated and got away with it."]},
                {"q": "Où veux-tu en venir ?", "a": ["What are you getting at?"]},
                {"q": "Ce temps me déprime.", "a": ["This weather gets me down.", "This weather is getting me down."]},
                {"q": "À quelle heure tu te lèves le samedi ?", "a": ["What time do you get up on Saturdays?"]},
                {"q": "Je n'ai pas encore trouvé le temps de lui répondre.", "a": ["I haven't got around to answering him yet.", "I haven't got round to answering her yet."]},
            ],
        },
    ],
}


def _rotate_mcq(ex):
    """Spread correct answers over a/b/c (deterministic rotation)."""
    for i, it in enumerate(ex["items"]):
        k = (i * 2 + 1) % len(it["options"])
        good = it["options"][it["a"]]
        opts = [o for o in it["options"] if o != good]
        opts.insert(k, good)
        it["options"], it["a"] = opts, k


_rotate_mcq(GET["exercises"][0])


def _get_quizlet():
    cards = []
    for v in GET_VERBS:
        for m in v["meanings"]:
            back = m["tr"] + (f" ({m['tag']})" if m.get("tag") else "")
            cards.append((m["q"], back))
    sets, size = [], 25
    n = (len(cards) + size - 1) // size
    per = (len(cards) + n - 1) // n  # balanced sets
    for i in range(n):
        chunk = cards[i * per:(i + 1) * per]
        sets.append({"name": f"Phrasal verbs 1 – GET ({i + 1}/{n})", "cards": chunk})
    return sets


GET["quizlet"] = _get_quizlet()

# ---------------------------------------------------------------------------
# French typography: espace insécable avant : ; ? ! » et après «
# Applied only to strings containing French (safe: English strings never
# contain a space before these signs).
# ---------------------------------------------------------------------------
NBSP = " "
NNBSP = " "  # fine insécable for ; ? !


def fr_typo(s):
    s = re.sub(r" ([:»])", NBSP + r"\1", s)
    s = re.sub(r" ([;?!])", NNBSP + r"\1", s)
    s = re.sub(r"« ", "«" + NBSP, s)
    s = re.sub(r"«(?=[^\s ])", "«" + NBSP, s)
    s = re.sub(r"(?<=[^\s  ])»", NBSP + "»", s)
    s = s.replace("6 h 30", "6" + NBSP + "h" + NBSP + "30")
    return s


def _walk(o):
    if isinstance(o, str):
        return fr_typo(o)
    if isinstance(o, list):
        return [_walk(x) for x in o]
    if isinstance(o, tuple):
        return tuple(_walk(x) for x in o)
    if isinstance(o, dict):
        return {k: (v if k in ("a",) and not isinstance(v, list) else _walk(v)) for k, v in o.items()}
    return o


INTRO = _walk(INTRO)
GET = _walk(GET)
LESSONS = [INTRO, GET]
