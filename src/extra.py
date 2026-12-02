# -*- coding: utf-8 -*-
# Strings added with the v2.1 redesign (demo map, photo credits) + map data.
X = {
 "fr": dict(min_unit="min", demo_eyebrow="Le principe", demo_h2="Combien de minutes pour un détour ?",
   demo_lead="Vous fixez un budget de détour. L'application élargit le couloir autour de votre route et vous montre ce qui s'y trouve. Essayez.",
   demo_label="Budget détour", demo_count="Lieux dans le couloir",
   demo_note="Carte schématique, distances à vol d'oiseau, neuf lieux parmi plus de 1,5 million. Dans l'application, le détour est calculé sur la route réelle.",
   legend_sel="Sélection Détour", legend_open="Données ouvertes", credits_h="Crédits photo", map_alt="Carte schématique du trajet Paris – Fécamp avec neuf lieux autour de la route",
   hero_place="RD 1006, Savoie"),
 "en": dict(min_unit="min", demo_eyebrow="The idea", demo_h2="How many minutes can you spare?",
   demo_lead="You set a detour budget. The app widens the corridor around your route and shows you what lies inside it. Try it.",
   demo_label="Detour budget", demo_count="Places in the corridor",
   demo_note="Schematic map, straight-line distances, nine places out of more than 1.5 million. In the app, the detour is calculated on real roads.",
   legend_sel="Détour selection", legend_open="Open data", credits_h="Photo credits", map_alt="Schematic map of the Paris – Fécamp drive with nine places around the route",
   hero_place="RD 1006, Savoie"),
 "de": dict(min_unit="Min.", demo_eyebrow="Das Prinzip", demo_h2="Wie viele Minuten Umweg dürfen es sein?",
   demo_lead="Sie legen ein Umweg-Budget fest. Die App verbreitert den Korridor entlang Ihrer Route und zeigt, was darin liegt. Probieren Sie es aus.",
   demo_label="Umweg-Budget", demo_count="Orte im Korridor",
   demo_note="Schematische Karte, Luftlinie, neun Orte von mehr als 1,5 Millionen. In der App wird der Umweg auf echten Straßen berechnet.",
   legend_sel="Détour-Auswahl", legend_open="Offene Daten", credits_h="Bildnachweise", map_alt="Schematische Karte der Strecke Paris – Fécamp mit neun Orten entlang der Route",
   hero_place="RD 1006, Savoyen"),
 "ru": dict(min_unit="мин", demo_eyebrow="Принцип", demo_h2="Сколько минут вы готовы потратить на крюк?",
   demo_lead="Вы задаёте бюджет крюка. Приложение расширяет коридор вокруг маршрута и показывает, что в него попадает. Попробуйте.",
   demo_label="Бюджет крюка", demo_count="Мест в коридоре",
   demo_note="Схематичная карта, расстояния по прямой, девять мест из более чем 1,5 миллиона. В приложении крюк считается по реальным дорогам.",
   legend_sel="Подборка Détour", legend_open="Открытые данные", credits_h="Авторы фотографий", map_alt="Схематичная карта маршрута Париж – Фекан с девятью местами вокруг дороги",
   hero_place="RD 1006, Савойя"),
}
# order of the six selection cards (matches C[lang]["places"]) and their département numbers
PLACE_KEYS = ["oak", "pont", "corderie", "fosse", "if", "ecorche"]
DEPT = {"oak": "76", "pont": "27", "corderie": "76", "fosse": "08", "if": "14", "ecorche": "27"}
CARD_ORDER = [("pont", 2, "50% 60%"), ("oak", 1, "55% 35%"), ("corderie", 1, "50% 30%"), ("fosse", 2, "50% 45%"), ("if", 1, "65% 50%"), ("ecorche", 1, "30% 50%")]

# --- schematic map Paris -> Fécamp (lat, lon), approximate, for illustration only
ROUTE = [(48.857,2.352),(48.88,2.20),(48.95,1.95),(48.975,1.70),(49.03,1.52),(49.10,1.38),(49.20,1.20),(49.245,1.185),(49.33,1.08),(49.385,1.02),(49.44,1.045),(49.485,1.035),(49.545,0.955),(49.59,0.85),(49.617,0.755),(49.652,0.59),(49.71,0.47),(49.757,0.375)]
SEINE = [(48.80,2.47),(48.86,2.35),(48.87,2.22),(48.90,2.15),(48.93,2.05),(48.98,1.90),(49.00,1.70),(49.08,1.63),(49.09,1.48),(49.17,1.34),(49.245,1.40),(49.235,1.25),(49.275,1.21),(49.30,1.15),(49.31,1.02),(49.37,1.10),(49.44,1.09),(49.36,0.96),(49.40,0.93),(49.48,0.88),(49.43,0.83),(49.47,0.80),(49.52,0.72),(49.44,0.57),(49.475,0.46)]
SEA = [(49.95,0.05),(49.95,1.14),(49.927,1.08),(49.868,0.71),(49.762,0.37),(49.707,0.205),(49.51,0.07),(49.50,0.05)]
ESTUARY = [(49.50,0.05),(49.485,0.12),(49.46,0.30),(49.475,0.46),(49.44,0.44),(49.425,0.25),(49.37,0.08),(49.36,0.05)]
CITIES = [("Paris",48.857,2.352,-12,-14,"end"),("Rouen",49.44,1.10,12,18,"start"),("Fécamp",49.757,0.375,12,-10,"start")]
# key, kind, name, lat, lon, label dx, dy, anchor
MAP_PLACES = [
 ("pont","sel","Pont de Saint-Pierre-du-Vauvray",49.232,1.222,-13,5,"end"),
 ("corderie","sel","Corderie Vallois",49.49,1.055,13,-6,"start"),
 ("oak","sel","Chêne d'Allouville-Bellefosse",49.597,0.677,-13,-8,"end"),
 ("ecorche","sel","Musée de l'Écorché, Le Neubourg",49.150,0.910,-13,5,"end"),
 ("","open","Maison de Monet, Giverny",49.075,1.533,-11,16,"end"),
 ("","open","Château de La Roche-Guyon",49.081,1.629,11,-8,"start"),
 ("","open","Château Gaillard",49.238,1.403,11,5,"start"),
 ("","open","Abbaye de Jumièges",49.432,0.819,-11,5,"end"),
 ("","open","Abbaye de Saint-Wandrille",49.529,0.767,-11,5,"end"),
]
