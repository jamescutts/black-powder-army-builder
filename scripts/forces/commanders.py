"""
Each side's commander at each battle, with a portrait from Wikimedia Commons, shown above that side's forces.
Run on each battle as it's written (see the generators), like ratings.py.

Portraits are public-domain paintings or prints; `thumb` builds Commons' own thumbnail address (at one of its
standard widths, 250px, as others are refused) for a file
from its exact name, so no lookup is needed once the name is known.
"""

import hashlib
import urllib.parse


def thumb(name: str, width: int = 250) -> str:
    """Commons' thumbnail of a file, by its exact name (spaces or underscores)"""
    name = name.replace(" ", "_")
    h = hashlib.md5(name.encode()).hexdigest()
    q = urllib.parse.quote(name)
    suffix = ".png" if name.lower().endswith(".svg") else ""
    return f"https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/{width}px-{q}{suffix}"


def original(name: str) -> str:
    """A Commons file's original, for one narrower than the standard thumbnail"""
    name = name.replace(" ", "_")
    h = hashlib.md5(name.encode()).hexdigest()
    return f"https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/{urllib.parse.quote(name)}"


def portrait(file, title, artist, date=None, focus="50% 20%", small=False):
    # A TIFF's thumbnail is a JPEG of its first page, under its own name
    src = original(file) if small else thumb(file)
    if file.lower().endswith((".tif", ".tiff")):
        stem = src.rsplit("/", 1)[0]
        src = f"{stem}/lossy-page1-250px-{urllib.parse.quote(file.replace(' ', '_'))}.jpg"
    p = {"src": src, "title": title, "artist": artist,
         "page": "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(file.replace(" ", "_")), "focus": focus}
    if date:
        p["date"] = date
    return p


PORTRAITS = {
    "wellington": portrait("Sir Arthur Wellesley, 1st Duke of Wellington.jpg", "Arthur Wellesley, Duke of Wellington", "Thomas Lawrence", focus="50% 18%"),
    "napoleon": portrait("Napoleon at Fontainebleau, 31 March 1814 (by Hippolyte Paul Delaroche).jpg", "Napoleon at Fontainebleau", "Paul Delaroche", "1840", "50% 22%"),
    "blucher": portrait("Blücher (nach Gebauer).jpg", "Gebhard Leberecht von Blücher", "after Ernst Gebauer"),
    "ney": portrait("Marechal Ney.jpg", "Marshal Michel Ney", "François Gérard", focus="50% 18%"),
    "grouchy": portrait("Emmanuel de Grouchy 2.jpg", "Marshal Emmanuel de Grouchy", "Jean-Sébastien Rouillard", "1835", "50% 10%"),
    "thielmann": portrait("Johann Adolf Freiherr von Thielmann.jpg", "Johann von Thielmann", "Anton Graff", focus="50% 14%"),
    "soult": portrait("Nicolas Jean de Dieu Soult.jpg", "Marshal Jean-de-Dieu Soult", "after Louis-Henri de Rudder", focus="50% 14%"),
    "junot": portrait("Junot, par Appiani.png", "Jean-Andoche Junot", "Andrea Appiani", focus="50% 22%"),
    "delaborde": portrait("Le général Henri-François Delaborde.jpg", "Henri-François Delaborde", "Jean-Antoine Pinchon", focus="50% 20%"),
    "yorck": portrait("Ludwig Yorck von Wartenburg.jpg", "Ludwig Yorck von Wartenburg", "Ernst Gebauer", "1835", "50% 28%"),
}
PORTRAITS.update({
    "beresford": portrait('Thomas Lawrence (1769-1830) - William Carr (1768–1854), Viscount Beresford, GCB - WM.1480-1948 - Apsley House.jpg', "William Carr Beresford", "Thomas Lawrence", "1818", "50% 16%"),
    "moore": portrait('Thomas Lawrence (1769-1830) - Lieutenant-General Sir John Moore (1761–1809), KB - NAM. 1966-07-22 - National Army Museum.jpg', "Sir John Moore", "Thomas Lawrence", "1805", "50% 18%"),
    "blake": portrait("El general Joaquín Blake y Joyes, por Manuel Ojeda.jpg", "Joaquín Blake", "Manuel Ojeda", focus="50% 18%"),
    "marmont": portrait("Marmont.jpg", "Marshal Auguste de Marmont", "Jean-Baptiste Paulin Guérin", "1837", "50% 16%"),
    "joseph": portrait("Joseph-Bonaparte.jpg", "Joseph Bonaparte, King of Spain", "François Gérard", focus="50% 14%"),
})
# The commanders of divisions and corps, for their forces' cards
PORTRAITS.update({
    "berthezene": portrait("Le L.ant G.al B.on Berthezène (BM 1901,1022.71).jpg", "Pierre Berthezène", "Étienne David", "1840s", "50% 16%"),
    "habert": portrait("Pierre Joseph Habert.JPG", "Pierre-Joseph Habert", "after Ambroise Tardieu", focus="50% 22%"),
    "girard": portrait("Le général Girard (Ecole française du XIXème siècle).jpg", "Jean-Baptiste Girard", "French School", focus="50% 20%"),
    "vichery": portrait("Louis Joseph Vichery.jpg", "Louis Joseph Vichery", "unknown artist", focus="50% 20%"),
    "friant": portrait("Général Louis Friant (2).jpg", "Louis Friant", "Ambroise Tardieu", focus="50% 20%"),
    "delort": portrait("Jacques-Antoine-Adrien Delort.jpg", "Jacques-Antoine-Adrien Delort", "Joseph-Marcellin Combette", focus="50% 20%"),
    "zieten": portrait("Zieten-by-Kruger.jpg", "Hans Ernst Karl von Zieten", "Franz Krüger", focus="50% 18%", small=True),
    "pirch": portrait("Georg Dubislav Ludwig von Pirch.png", "Georg von Pirch", "unknown artist", focus="50% 20%", small=True),
})
# Quatre Bras, Waterloo and Wavre divisional / corps commanders
PORTRAITS.update({
    # French
    "foy": portrait("Maximilien Foy 1.jpg", "Maximilien Sébastien Foy", "unknown artist", focus="50% 20%"),
    "jerome": portrait("Jérôme Bonaparte (Kinson).jpg", "Jérôme Bonaparte, King of Westphalia", "after François Kinson", focus="50% 18%"),
    "bulow": portrait("Friedrich Wilhelm Freiherr von Bulow.jpg", "Friedrich Wilhelm Bülow von Dennewitz", "unknown artist", focus="50% 20%"),
    "hirschfeld": portrait("Karl Friedrich von Hirschfeld (Krethlow).jpg", "Karl Friedrich von Hirschfeld", "Johann Ferdinand Krethlow", focus="50% 22%", small=True),
    "macdonald": portrait("MacDonald par Antoine Jean Gros.jpg", "Marshal Jacques Macdonald", "Antoine-Jean Gros", focus="50% 18%"),
    "sacken": portrait("Fabian Wilhelm von Osten-Sacken.jpg", "Fabian von der Osten-Sacken", "George Dawe", "1820", "50% 18%"),
    "langeron": portrait("Langeron A F.jpg", "Count Alexandre de Langeron", "George Dawe", "before 1825", "50% 18%"),
    "kleist": portrait("Hermann Scherenberg-Friedrich Graf Kleist von Nollendorf.jpg", "Friedrich Kleist von Nollendorf", "Hermann Scherenberg", "1863", "50% 20%"),
    # British / King's German Legion
    "picton": portrait("Sir Thomas Picton by Sir Martin Archer Shee.jpg", "Sir Thomas Picton", "Martin Archer Shee", focus="50% 20%"),
    "uxbridge": portrait("Thomas Lawrence (1769-1830) - Henry William Paget (1768–1854), 1st Marquess of Anglesey, KG - WM.1474-1948 - Apsley House.jpg", "Henry Paget, Earl of Uxbridge", "Thomas Lawrence", "1818", "50% 16%"),
    "cooke": portrait("Portrait of General Sir George Cooke (1768–1837) (by Jan Willem Pieneman).jpg", "Sir George Cooke", "Jan Willem Pieneman", focus="50% 20%"),
    "lambert": portrait("John-lambert-waterloo.jpg", "Sir John Lambert", "William Salter", focus="50% 20%"),
    # Dutch-Belgian
    "perponcher": portrait("Graaf de Perponcher, H.jpg", "H.G. de Perponcher Sedlnitsky", "P.H.K. van Schendel", focus="50% 20%"),
    "chasse": portrait("General D H Chassé.jpg", "David Hendrik Chassé", "Jan Willem Pieneman", "1832", "50% 20%"),
    # Brunswick
    "brunswick": portrait("Herzog von Braunschweig-Oels.jpg", "Friedrich Wilhelm, Duke of Brunswick-Oels", "Johann Christian Ludwig Tunica", focus="50% 20%"),
})
# More 1815 divisional commanders, found on a second, slower search of Commons
PORTRAITS.update({
    "bachelu": portrait("Général Gilbert Désiré Joseph Bachelu.jpg", "Gilbert Bachelu", "Forestier", "1818", "50% 20%"),
    "pire": portrait("Portrait d'Hippolyte Marie Guillaume de Rosnyvinen (1778-1850) général et comte d'Empire.jpg", "Hippolyte de Piré", "Emmanuel Lauret", "1842", "50% 20%"),
    "marcognet": portrait("Pierre-Louis Binet de Marcognet.jpg", "Pierre-Louis Binet de Marcognet", "unknown artist", focus="50% 20%"),
    "durutte": portrait("General Durutte by François Böhm 1.jpg", "Pierre-François Durutte", "François Böhm", focus="50% 20%"),
    "simmer": portrait("BOYER 2353 - Le Lieutenant général baron Simmer, Ancien député du Puy-de-Dôme.jpg", "François Simmer", "unknown artist", focus="50% 20%"),
    "jeanin": portrait("Jean-Baptiste Jeanin.jpg", "Jean-Baptiste Jeanin", "Jacques-Louis David", "1810", "50% 20%"),
    "wathier": portrait("Pierre Wathier de Saint-Alphonse.jpg", "Pierre Wathier", "unknown artist", focus="50% 20%"),
    "lheritier": portrait("Général Samuel François Lhéritier de Chézelles.jpg", "Samuel-François Lhéritier", "unknown artist", focus="50% 20%"),
    "jacquinot": portrait("Riesener - Le colonel baron C.-C. Jacquinot (1772-1848) en tenue de colonel du 11e chasseurs à cheval.jpg", "Charles-Claude Jacquinot", "Henri-François Riesener", focus="50% 20%"),
    "drouot": portrait("Le général Antoine Drouot (1774-1847).jpg", "Antoine Drouot", "unknown artist", "1816", "50% 20%"),
    "lefebvre_desnouettes": portrait("Général Charles Lefebvre Desnouettes (2).jpg", "Charles Lefebvre-Desnouettes", "unknown artist", focus="50% 20%"),
    "clinton": portrait("Henry Clinton (1771-1829).jpg", "Sir Henry Clinton", "Samuel William Reynolds", "1827", "50% 20%"),
    "vandeleur": portrait("Sir John Ormsby Vandeleur by William Salter.jpg", "Sir John Ormsby Vandeleur", "William Salter", focus="50% 20%"),
    "kruse": portrait("August von Kruse.jpg", "August von Kruse", "unknown artist", focus="50% 20%"),
})
# 1812, the Riga front (George Dawe's Military Gallery portraits)
PORTRAITS.update({
    "steinheil": portrait("Fabian F. von Steinheil.jpg", "Fabian von Steinheil", "George Dawe", focus="50% 18%"),
    "lowis": portrait("FriedrichvonLowisofMenar.jpg", "Friedrich von Löwis of Menar", "George Dawe", focus="50% 18%"),
    "essen": portrait("Essen Ivan N.jpg", "Magnus Gustav von Essen", "George Dawe", focus="50% 18%"),
})
# No public-domain portrait found for: Lefol, Pécheux, Hulot, Strolz, Teste (Wavre/Ligny); Kellermann the younger,
# Alten, Quiot, Donzelot, Roussel d'Hurbal, Duhesme (1815); Grawert, Horn, Alexeyev, Rachmanov (1812 campaign).
# Their force cards show the flag only.
EXTRA = {}

COMMANDERS = {
    "ligny": {"French": ("Napoleon", "napoleon"), "Prussian": ("Field Marshal Blücher", "blucher")},
    "quatre-bras": {"French": ("Marshal Ney", "ney"), "Anglo-allied": ("The Duke of Wellington", "wellington")},
    "waterloo": {"Anglo-allied": ("The Duke of Wellington", "wellington"), "French": ("Napoleon", "napoleon"), "Prussian": ("Field Marshal Blücher", "blucher")},
    "wavre": {"French": ("Marshal Grouchy", "grouchy"), "Prussian": ("Lt-Gen von Thielmann", "thielmann")},
    "eckau": {"Prussian": ("Gen-Lt von Grawert", "grawert"), "Russian": ("Maj-Gen Löwis of Menar", "lowis")},
    "mesoten": {"Prussian": ("Gen-Lt von Yorck", "yorck"), "Russian": ("Lt-Gen Count Steinheil", "steinheil")},
    "dahlenkirchen": {"Prussian": ("Gen-Lt von Yorck", "yorck"), "Russian": ("Lt-Gen von Essen", "essen")},
    "mir": {"Polish": ("Gén. de Division Rożniecki", "rozniecki"), "Russian": ("General Platov", "platov")},
    "romanov": {"Polish": ("Gén. de Division Latour-Maubourg", "latour_maubourg"), "Russian": ("General Platov", "platov")},
    "kobrin": {"Saxon": ("Gen-Maj von Klengel", "klengel"), "Russian": ("General Tormasov", "tormasov")},
    "klyastitsy": {"French": ("Marshal Oudinot", "oudinot"), "Russian": ("Lt-Gen Count Wittgenstein", "wittgenstein")},
    "saltanovka": {"French": ("Marshal Davout", "davout"), "Russian": ("Lt-Gen Raevsky", "raevsky")},
    "ostrovno": {"French": ("Marshal Murat", "murat"), "Russian": ("Lt-Gen Count Ostermann-Tolstoy", "ostermann")},
    "medina-de-rioseco": {"French": ("Marshal Bessières", "bessieres"), "Spanish": ("Gen Blake, with Gen Cuesta", "blake")},
    "bailen": {"French": ("Gén. Dupont", "dupont"), "Spanish": ("Gen Castaños", "castanos")},
    "bussaco": {"French": ("Marshal Masséna", "massena"), "Anglo-Portuguese": ("Viscount Wellington", "wellington")},
    "fuentes-de-onoro": {"Anglo-Portuguese": ("Viscount Wellington", "wellington"), "French": ("Marshal Masséna", "massena")},
    "sorauren": {"French": ("Marshal Soult", "soult"), "Anglo-Portuguese": ("The Marquess of Wellington", "wellington")},
    "orthez": {"French": ("Marshal Soult", "soult"), "Anglo-Portuguese": ("The Marquess of Wellington", "wellington")},
    "polotsk": {"French": ("Marshal Oudinot", "oudinot"), "Bavarian": ("Gén. Gouvion Saint-Cyr", "saint_cyr"), "Russian": ("Lt-Gen Count Wittgenstein", "wittgenstein")},
    "polotsk-2": {"French": ("Marshal Gouvion Saint-Cyr", "saint_cyr"), "Bavarian": ("Gen-Lt von Wrede", "wrede"), "Russian": ("Lt-Gen Count Wittgenstein", "wittgenstein")},
    "valutino": {"French": ("Marshal Ney", "ney"), "Russian": ("General Barclay de Tolly", "barclay")},
    "tarutino": {"French": ("Marshal Murat", "murat"), "Russian": ("General Bennigsen", "bennigsen")},
    "maloyaroslavets": {"French": ("Prince Eugène", "eugene"), "Russian": ("General Dokhturov", "dokhturov")},
    "vyazma": {"French": ("Marshal Davout, with Eugène and Ney", "davout"), "Russian": ("General Miloradovich", "miloradovich")},
    "krasnoi": {"French": ("Napoleon", "napoleon"), "Russian": ("Field Marshal Kutuzov", "kutuzov")},
    "smolensk": {"French": ("Napoleon", "napoleon"), "Russian": ("General Barclay de Tolly", "barclay")},
    "borodino": {"French": ("Napoleon", "napoleon"), "Russian": ("General Kutuzov", "kutuzov")},
    "berezina": {"French": ("Napoleon", "napoleon"), "Russian": ("General Wittgenstein, with Admiral Chichagov", "wittgenstein")},
    "gorodechno": {"Austrian": ("Prince Schwarzenberg", "schwarzenberg"), "Saxon": ("Général Reynier", "reynier"), "Russian": ("General Tormasov", "tormasov")},
    "rolica": {"Anglo-Portuguese": ("Sir Arthur Wellesley", "wellington"), "French": ("Gén. de Division Delaborde", "delaborde")},
    "vimeiro": {"Anglo-Portuguese": ("Sir Arthur Wellesley", "wellington"), "French": ("Gén. Junot", "junot")},
    "albuera": {"Anglo-Portuguese": ("Marshal Beresford", "beresford"), "Spanish": ("Gen. Joaquín Blake", "blake"), "French": ("Marshal Soult", "soult")},
    "corunna": {"British": ("Lt-Gen Sir John Moore", "moore"), "French": ("Marshal Soult", "soult")},
    "talavera": {"British": ("Sir Arthur Wellesley", "wellington"), "French": ("King Joseph, with Marshal Jourdan", "joseph")},
    "salamanca": {"Anglo-Portuguese": ("The Earl of Wellington", "wellington"), "French": ("Marshal Marmont", "marmont")},
    "vitoria": {"Anglo-Allied": ("The Marquess of Wellington", "wellington"), "Spanish": ("Under Wellington", "wellington"),
                "French": ("King Joseph, with Marshal Jourdan", "joseph")},
}


# 1813: the War of Liberation
COMMANDERS.update({
    "mockern": {"French": ("Eugène de Beauharnais", "eugene"), "Russian": ("Lt-Gen Berg", "berg"), "Prussian": ("Gen-Lt von Yorck", "yorck")},
    "lutzen": {"French": ("Napoleon", "napoleon"), "Russian": ("General Wittgenstein", "wittgenstein"), "Prussian": ("General Blücher", "blucher")},
    "bautzen": {"French": ("Marshal Ney", "ney"), "Russian": ("General Barclay de Tolly", "barclay"), "Prussian": ("General Blücher", "blucher")},
    "grossbeeren": {"Saxon": ("Général Reynier", "reynier"), "French": ("Marshal Oudinot", "oudinot"), "Prussian": ("Gen-Lt von Bülow", "bulow")},
    "wartenburg": {"French": ("Général Bertrand", "bertrand"), "Prussian": ("Gen-Lt von Yorck", "yorck")},
    "dennewitz": {"French": ("Marshal Ney", "ney"), "Saxon": ("Général Reynier", "reynier"), "Prussian": ("Gen-Lt von Bülow", "bulow"), "Russian": ("Maj-Gen Baron Pahlen", "pahlen")},
    "katzbach": {"French": ("Marshal Macdonald", "macdonald"), "Prussian": ("General Blücher", "blucher"), "Russian": ("Gen-Lt Baron Sacken, with Langeron", "sacken")},
    "reichenbach": {"French": ("Napoleon", "napoleon"), "Russian": ("General Miloradovich", "miloradovich")},
    "mockern-leipzig": {"French": ("Marshal Marmont", "marmont"), "Prussian": ("Gen-Lt von Yorck", "yorck")},
    "luckau": {"French": ("Marshal Oudinot", "oudinot"), "Prussian": ("Gen-Lt von Bülow", "bulow")},
    "rippach": {"French": ("Napoleon, with Marshal Ney", "napoleon"), "Russian": ("Gen-Lt Winzingerode", "winzingerode")},
    "haynau": {"French": ("Gén. de Division Maison", "maison"), "Prussian": ("General Blücher", "blucher")},
    "plagwitz": {"French": ("Gén. de Division Puthod", "puthod"), "Russian": ("General Langeron", "langeron")},
    "hagelberg": {"French": ("Gén. de Division Girard", "girard"), "Prussian": ("Gen-Maj von Hirschfeld", "hirschfeld")},
    "brienne": {"French": ("Napoleon", "napoleon"), "Russian": ("Field Marshal Blücher", "blucher")},
    "champaubert": {"French": ("Napoleon", "napoleon"), "Russian": ("Gen-Lt Olsufiev", "olsufiev")},
    "montmirail": {"French": ("Napoleon", "napoleon"), "Russian": ("Gen-Lt Baron Sacken", "sacken"), "Prussian": ("Gen-Lt von Yorck", "yorck")},
    "chateau-thierry": {"French": ("Napoleon", "napoleon"), "Prussian": ("Gen-Lt von Yorck", "yorck"), "Russian": ("Gen-Lt Baron Sacken", "sacken")},
    "vauchamps": {"French": ("Napoleon", "napoleon"), "Prussian": ("Field Marshal Blücher", "blucher"), "Russian": ("Gen-Lt Kaptsevich", "kaptsevich")},
    "mormant": {"French": ("Napoleon", "napoleon"), "Russian": ("Gen-Lt Count Pahlen", "pahlen"), "Austrian": ("FML Hardegg", None), "Bavarian": ("Gen-Lt Lamotte", None)},
    "montereau": {"French": ("Napoleon", "napoleon"), "Württemberg": ("The Crown Prince of Württemberg", None), "Austrian": ("Under the Crown Prince", None)},
    "bar-sur-aube": {"French": ("Marshal Oudinot", "oudinot"), "Russian": ("General Wittgenstein", "wittgenstein"), "Bavarian": ("General Wrede", "wrede"), "Austrian": ("Under Wrede", "wrede")},
    "laubressel": {"French": ("Marshal Macdonald", "macdonald"), "Russian": ("General Wittgenstein", "wittgenstein"), "Bavarian": ("General Wrede", "wrede"), "Württemberg": ("The Crown Prince of Württemberg", None), "Austrian": ("FZM Gyulai", None)},
    "craonne": {"French": ("Napoleon", "napoleon"), "Russian": ("Gen-Lt Count Vorontsov", "vorontsov")},
    "laon": {"French": ("Napoleon", "napoleon"), "Prussian": ("Field Marshal Blücher", "blucher"), "Russian": ("Under Blücher", "blucher")},
    "reims": {"French": ("Napoleon", "napoleon"), "Russian": ("Gen-Lt Count Saint-Priest", "st_priest"), "Prussian": ("Gen-Maj von Jagow", None)},
    "limonest": {"French": ("Marshal Augereau", None), "Austrian": ("Prince Philipp of Hesse-Homburg", None)},
    "arcis-sur-aube": {"French": ("Napoleon", "napoleon"), "Bavarian": ("General Wrede", "wrede"), "Austrian": ("Field Marshal Schwarzenberg", "schwarzenberg"), "Württemberg": ("Under Schwarzenberg", "schwarzenberg"), "Russian": ("Under Schwarzenberg", "schwarzenberg"), "Prussian": ("Under Schwarzenberg", "schwarzenberg")},
    "fere-champenoise": {"French": ("Marshal Marmont", "marmont"), "Russian": ("Tsar Alexander, with Schwarzenberg", "schwarzenberg"), "Austrian": ("Under Schwarzenberg", "schwarzenberg"), "Württemberg": ("The Crown Prince of Württemberg", None)},
    "saint-dizier": {"French": ("Napoleon", "napoleon"), "Russian": ("Gen-Lt Winzingerode", "winzingerode")},
    "paris": {"French": ("King Joseph, with Marshals Marmont and Mortier", "joseph"), "Russian": ("General Barclay de Tolly", "barclay"), "Prussian": ("Field Marshal Blücher", "blucher"), "Württemberg": ("The Crown Prince of Württemberg", None), "Austrian": ("Under the Crown Prince", None)},
    "la-rothiere": {"French": ("Napoleon", "napoleon"), "Russian": ("Field Marshal Blücher", "blucher"), "Austrian": ("Under Blücher", "blucher"),
                    "Württemberg": ("Under Blücher", "blucher"), "Bavarian": ("Under Blücher", "blucher"),
                    "Prussian": ("Under Blücher", "blucher")},
    "hanau": {"French": ("Napoleon", "napoleon"), "Bavarian": ("General Wrede", "wrede"), "Austrian": ("Under Wrede", "wrede"), "Russian": ("Under Wrede", "wrede")},    "dresden": {"French": ("Napoleon", "napoleon"), "Austrian": ("Field Marshal Schwarzenberg", "schwarzenberg"),
                "Russian": ("General Barclay de Tolly, with Wittgenstein", "barclay"), "Prussian": ("Gen-Lt von Kleist", "kleist")},    "kulm": {"French": ("General Vandamme", None), "Russian": ("Gen-Lt Count Ostermann-Tolstoy, then Barclay de Tolly", "ostermann"),
             "Austrian": ("FML Count Colloredo-Mansfeld", None), "Prussian": ("Gen-Lt von Kleist", "kleist")},    "leipzig": {"French": ("Napoleon", "napoleon"), "Austrian": ("Field Marshal Schwarzenberg", "schwarzenberg"),
                "Russian": ("General Barclay de Tolly, with Bennigsen", "barclay"), "Prussian": ("Field Marshal Blücher", "blucher"),
                "Swedish": ("The Crown Prince of Sweden", "bernadotte")},    "gohrde": {"French": ("Gén. de Division Pécheux", None), "Russian": ("Gen-Lt Count Wallmoden", None),
               "Prussian": ("Under Wallmoden", None), "British": ("Under Wallmoden", None)},
    "altenburg": {"French": ("Gén. de Division Lefebvre-Desnouettes", "lefebvre_desnouettes"), "Russian": ("Gen-Lt Thielmann, with Platov", "thielmann"),
                  "Austrian": ("Col Mensdorff-Pouilly", "mensdorff"), "Prussian": ("Under Thielmann", "thielmann")},    "liebertwolkwitz": {"French": ("Marshal Murat", "murat"), "Russian": ("General Wittgenstein", "wittgenstein"),
                        "Prussian": ("Gen-Lt von Kleist", "kleist"), "Austrian": ("General Klenau", None)},    "lowenberg": {"French": ("Napoleon", "napoleon"), "Prussian": ("General Blücher", "blucher"), "Russian": ("Under Blücher", "blucher")},
    "goldberg": {"French": ("Général Lauriston", None), "Prussian": ("Under Blücher", "blucher"), "Russian": ("General Langeron", "langeron")},    "luneburg": {"French": ("Gén. de Division Morand", None), "Russian": ("Gen-Maj von Dörnberg, with Chernyshev", None),
                 "Prussian": ("Maj von Borcke", None)},
    "kitzen": {"French": ("Gén. de Division Fournier, under the Duke of Padua", None), "Prussian": ("Maj von Lützow", None)},
})

# A force's own commander, by force id, for a portrait on its card
FORCE_PORTRAITS: dict[str, str] = {
    # Ligny
    "ligny-berthezene": "berthezene", "ligny-habert": "habert", "ligny-girard": "girard", "ligny-vichery": "vichery",
    "ligny-middle-guard": "friant", "ligny-delort": "delort",
    "ligny-prussian-i-corps": "zieten", "ligny-prussian-ii-corps": "pirch", "ligny-prussian-iii-corps": "thielmann",
    # Quatre Bras
    "quatre-bras-foy": "foy", "quatre-bras-jerome": "jerome",
    "quatre-bras-picton": "picton", "quatre-bras-brunswick": "brunswick",
    "quatre-bras-cooke": "cooke", "quatre-bras-perponcher": "perponcher",
    # Waterloo — French
    "waterloo-foy": "foy", "waterloo-jerome": "jerome",
    "waterloo-delort": "delort", "waterloo-middle-guard": "friant",
    # Waterloo — Allied
    "waterloo-picton": "picton", "waterloo-cooke": "cooke",
    "waterloo-lambert": "lambert", "waterloo-heavy-cavalry": "uxbridge",
    "waterloo-perponcher": "perponcher", "waterloo-chasse": "chasse", "waterloo-brunswick": "brunswick",
    "waterloo-prussian-iv-corps": "bulow", "waterloo-prussian-i-corps": "zieten",
    # Wavre — French
    "wavre-habert": "habert", "wavre-berthezene": "berthezene", "wavre-vichery": "vichery",
    # Wavre — Prussian
    "wavre-prussian-iii-corps": "thielmann",
    # 1812
    "eckau-lowis": "lowis", "mesoten-prussian-corps": "yorck", "dahlenkirchen-lowis": "lowis",
    "mir-rozniecki": "rozniecki", "mir-platov": "platov", "romanov-przebendowski": "latour_maubourg", "romanov-platov": "platov",
    "kobrin-tormasov": "tormasov", "gorodechno-bianchi": "bianchi", "gorodechno-lambert": "lambert",
    "gorodechno-kamensky": "kamensky", "gorodechno-nazimov": "nazimov", "gorodechno-udom": "udom",
    "klyastitsy-legrand": "legrand", "klyastitsy-verdier": "verdier", "klyastitsy-cavalry": "doumerc",
    "klyastitsy-kulnev": "kulnev", "klyastitsy-berg": "berg", "klyastitsy-sazonov": "sazonov",
    "saltanovka-dessaix": "dessaix", "saltanovka-compans": "compans", "saltanovka-cavalry": "bordessoulle",
    "saltanovka-kolubakin": "raevsky", "saltanovka-paskevich": "paskevich",
    "ostrovno-bruyere": "bruyere", "ostrovno-delzons": "delzons", "ostrovno-bakhmetev": "bakhmetev",
    "ostrovno-cavalry": "ostermann", "ostrovno-konovnitsyn": "konovnitsyn", "ostrovno-pahlen": "pahlen",
    # The Peninsula: commanders whose portraits we already have
    "rolica-centre": "wellington", "rolica-delaborde": "delaborde",
    "vimeiro-hill": "wellington", "vimeiro-delaborde": "delaborde", "vimeiro-reserve-fr": "junot",
    "albuera-girard": "girard", "albuera-werle": "soult", "albuera-latour-maubourg": "latour_maubourg",
    "corunna-delaborde": "delaborde",
    "talavera-hill": "wellington", "talavera-sebastiani": "sebastiani", "talavera-dragoons": "latour_maubourg",
    "salamanca-pakenham": "wellington", "salamanca-clinton": "clinton", "salamanca-portuguese": "pack", "salamanca-foy": "foy",
    "vitoria-light": "wellington", "vitoria-picton": "picton",
    # The Peninsula's divisional commanders
    "rolica-ferguson": "ferguson",
    "vimeiro-eastern-ridge": "ferguson",
    "vimeiro-reserve": "spencer",
    "vimeiro-loison": "loison",
    "albuera-cole": "cole",
    "albuera-lumley": "lumley",
    "albuera-zayas": "zayas",
    "albuera-ballesteros": "ballesteros",
    "albuera-gazan": "gazan",
    "corunna-baird": "baird",
    "corunna-hope": "hope",
    "corunna-paget": "paget_edward",
    "corunna-fraser": "fraser",
    "corunna-merle": "merle",
    "corunna-mermet": "mermet",
    "corunna-cavalry": "lahoussaye",
    "talavera-sherbrooke": "sherbrooke",
    "talavera-ruffin": "ruffin",
    "talavera-villatte": "villatte",
    "salamanca-cole": "cole",
    "salamanca-heavy": "cotton",
    "salamanca-light-cav": "cotton",
    "salamanca-clausel": "clausel",
    "salamanca-bonet": "bonet",
    "salamanca-ferey": "ferey",
    "vitoria-morillo": "morillo",
    "vitoria-cole": "cole",
    "vitoria-dalhousie": "dalhousie",
    "vitoria-portuguese": "graham",
    "vitoria-heavy": "cotton",
    "vitoria-villatte": "villatte",
    "vitoria-conroux": "conroux",
    "vitoria-darmagnac": "darmagnac",
    "medina-merle": "merle",
    "medina-blake": "blake",
    "bussaco-merle": "merle",
    "bussaco-marchand": "marchand",
    "bussaco-mermet": "mermet",
    "bussaco-loison": "loison",
    "bussaco-spencer": "spencer",
    "bussaco-cole": "cole",
    "bussaco-portuguese": "pack",
    "fuentes-spencer": "spencer",
    "fuentes-picton": "picton",
    "fuentes-cavalry": "cotton",
    "fuentes-ferey": "ferey",
    "fuentes-marchand": "marchand",
    "fuentes-mermet": "mermet",
    "fuentes-conroux": "conroux",
    "sorauren-conroux": "conroux",
    "sorauren-foy": "foy",
    "sorauren-lamartiniere": "lamartiniere",
    "sorauren-cole": "cole",
    "sorauren-pack": "pack",
    "sorauren-picton": "picton",
    "orthez-foy": "foy",
    "orthez-darmagnac": "darmagnac",
    "orthez-cole": "cole",
    "orthez-picton": "picton",
    "orthez-clinton": "clinton",
    "orthez-hussars": "cotton",
    "polotsk-legrand": "legrand",
    "polotsk-eighth": "verdier",
    "polotsk-merle": "merle",
    "polotsk-cavalry": "doumerc",
    "polotsk-deroy": "deroy",
    "polotsk-wrede": "wrede",
    "polotsk-helfreich": "helfreich",
    "polotsk-berg": "berg",
    "polotsk-sazonov": "sazonov",
    "polotsk-2-legrand": "legrand",
    "polotsk-2-eighth": "maison",
    "polotsk-2-merle": "merle",
    "polotsk-2-cavalry": "doumerc",
    "polotsk-2-bavarians": "wrede",
    "polotsk-2-yashvil": "yashvil",
    "polotsk-2-steinheil": "steinheil",
    "polotsk-2-berg": "berg",
    "valutino-marchand": "marchand",
    "valutino-konovnitsyn": "konovnitsyn",
    "valutino-stroganov": "stroganov",
    "valutino-bakhmetev": "bakhmetev",
    "tarutino-sebastiani": "murat",
    "tarutino-16th": "zajaczek",
    "tarutino-18th": "kniaziewicz",
    "tarutino-claparede": "claparede",
    "tarutino-orlov-denisov": "orlov_denisov",
    "tarutino-eugen": "eugen_wurttemberg",
    "maloyaroslavets-delzons": "delzons",
    "maloyaroslavets-broussier": "broussier",
    "maloyaroslavets-pino": "pino",
    "maloyaroslavets-12th": "raevsky",
    "maloyaroslavets-paskevich": "paskevich",
    "vyazma-compans": "compans",
    "vyazma-dessaix": "dessaix",
    "vyazma-broussier": "broussier",
    "vyazma-pino": "pino",
    "vyazma-16th": "zajaczek",
    "vyazma-eugen": "eugen_wurttemberg",
    "vyazma-paskevich": "paskevich",
    "vyazma-platov": "platov",
    "krasnoi-roguet": "roguet",
    "krasnoi-compans": "compans",
    "krasnoi-konovnitsyn": "konovnitsyn",
    "krasnoi-stroganov": "stroganov",
    "krasnoi-paskevich": "paskevich",
    "krasnoi-kolubakin": "raevsky",
    "krasnoi-eugen": "eugen_wurttemberg",
    "smolensk-marchand": "marchand",
    "smolensk-friant": "friant",
    "smolensk-16th": "zajaczek",
    "smolensk-18th": "kniaziewicz",
    "smolensk-kolubakin": "raevsky",
    "smolensk-paskevich": "paskevich",
    "smolensk-konovnitsyn": "konovnitsyn",
    "smolensk-eugen": "eugen_wurttemberg",
    "borodino-compans": "compans",
    "borodino-dessaix": "dessaix",
    "borodino-friant": "friant",
    "borodino-morand": "morand",
    "borodino-gerard": "gerard",
    "borodino-marchand": "marchand",
    "borodino-delzons": "delzons",
    "borodino-broussier": "broussier",
    "borodino-16th": "zajaczek",
    "borodino-18th": "kniaziewicz",
    "borodino-tharreau": "tharreau",
    "borodino-ochs": "ochs",
    "borodino-roguet": "roguet",
    "borodino-claparede": "claparede",
    "borodino-bruyere": "bruyere",
    "borodino-valence": "bordessoulle",
    "borodino-pajol": "pajol",
    "borodino-wathier-defrance": "montbrun",
    "borodino-grouchy": "grouchy",
    "borodino-thielmann": "thielmann",
    "borodino-eugen": "eugen_wurttemberg",
    "borodino-23rd": "bakhmetev",
    "borodino-delaborde": "delaborde", "borodino-guard-cavalry": "lefebvre_desnouettes",
    "borodino-uvarov": "uvarov",
    "borodino-korff": "korff",
    "borodino-platov": "platov",
    "borodino-12th": "raevsky",
    "borodino-paskevich": "paskevich",
    "borodino-neverovsky": "neverovsky",
    "borodino-vorontsov": "vorontsov",
    "borodino-konovnitsyn": "konovnitsyn",
    "borodino-stroganov": "stroganov",
    "borodino-2nd-cuirassiers": "duka",
    "borodino-sievers": "sievers",
    "berezina-legrand": "legrand",
    "berezina-maison": "maison",
    "berezina-merle": "merle",
    "berezina-doumerc": "doumerc",
    "berezina-steinheil": "steinheil",
    "berezina-berg": "berg",
    "gorodechno-frimont": "frimont", "gorodechno-funck": "funck", "gorodechno-lecoq": "lecoq",
    # Found on the second search
    "quatre-bras-bachelu": "bachelu", "waterloo-bachelu": "bachelu", "quatre-bras-pire": "pire",
    "waterloo-marcognet": "marcognet", "waterloo-durutte": "durutte", "waterloo-simmer": "simmer",
    "waterloo-jeanin": "jeanin", "waterloo-wathier": "wathier", "waterloo-lheritier": "lheritier",
    "waterloo-jacquinot": "jacquinot", "waterloo-old-guard": "drouot", "waterloo-guard-cavalry": "lefebvre_desnouettes",
    "waterloo-clinton": "clinton", "waterloo-vandeleur-vivian": "vandeleur", "waterloo-kruse": "kruse",
}


def apply(battle: dict) -> dict:
    for f in battle["forces"]:
        key = FORCE_PORTRAITS.get(f["id"])
        if key and (PORTRAITS.get(key) or EXTRA.get(key)):
            f["portrait"] = PORTRAITS.get(key) or EXTRA.get(key)
    sides = COMMANDERS.get(battle["id"])
    if not sides:
        return battle
    out = {}
    for side, (name, key) in sides.items():
        entry = {"commander": name}
        p = PORTRAITS.get(key) or EXTRA.get(key)
        if p:
            entry["portrait"] = p
        out[side] = entry
    battle["sides"] = out
    return battle


# 1812: Bagration's retreat and the southern flank
PORTRAITS.update({
    "platov": portrait("Thomas Phillips - Portrait of Matvei Platov - WGA17404.jpg", "Matvei Platov", "Thomas Phillips", "1814", "50% 16%"),
    "rozniecki": portrait("Aleksander Rożniecki 1.PNG", "Aleksander Rożniecki", "unknown artist"),
    "latour_maubourg": portrait("Général Marie Victor Nicolas de Fay de La Tour Maubourg.jpg", "Marie-Victor de Latour-Maubourg", "unknown artist", small=True),
    "vasilchikov": portrait("Vasilchikov 2 Dmitry Vasilyevich.jpg", "Dmitry Vasilchikov", "workshop of George Dawe", focus="50% 18%"),
    "kuteinikov": portrait("Kuteinikov D E.jpg", "Dmitry Kuteinikov", "George Dawe", focus="50% 18%"),
    "tormasov": portrait("Tormasov.jpg", "Alexander Tormasov", "workshop of George Dawe", focus="50% 18%"),
    "lambert": portrait("Lambert Karl Osipovich.jpg", "Karl de Lambert", "workshop of George Dawe", focus="50% 18%"),
})

# Gorodechno's divisional commanders
PORTRAITS.update({
    "kamensky": portrait("Kamensky Sergey Mihailovich.jpg", "Count Sergei Kamensky", "unknown artist", focus="50% 18%"),
    "nazimov": portrait("Nazimov Fyodor Viktorovich.jpg", "Fyodor Nazimov", "workshop of George Dawe", focus="50% 18%"),
    "udom": portrait("Udom 2 Evstafy Evstafyevich.jpg", "Yevstafy Udom", "George Dawe", focus="50% 18%"),
    "frimont": portrait("Johann Frimont.jpg", "Johann Maria Philipp Frimont", "Josef Kriehuber", "1832", "50% 16%"),
    "funck": portrait("Karl Wilhelm Ferdinand von Funck.jpg", "Karl Wilhelm Ferdinand von Funck", "Anton Graff", "1804", "50% 18%"),
    "lecoq": portrait("Karl Christian Erdmann von Le Coq.jpg", "Karl Christian Erdmann von Le Coq", "M. Knäbig", focus="50% 18%"),
})

# Klyastitsy
PORTRAITS.update({
    "wittgenstein": portrait("Pjotr-christianowitsch-wittgenstein.jpg", "Count Peter Wittgenstein", "George Dawe", focus="50% 18%"),
    "kulnev": portrait("Kulnev.jpg", "Yakov Kulnev", "George Dawe", focus="50% 18%"),
    "berg": portrait("Berg 1 Grigory Maximobich.jpg", "Grigory Berg", "George Dawe", focus="50% 18%"),
    "sazonov": portrait("Sazonov 1 Ivan Terentyevich.jpg", "Ivan Sazonov", "workshop of George Dawe", focus="50% 18%"),
    "oudinot": portrait("Nicolas Charles Oudinot by Robert Lefèvre.jpg", "Marshal Nicolas Oudinot", "Robert Lefèvre", "1811", "50% 16%"),
    "legrand": portrait("Général Claude Juste Alexandre Legrand.jpg", "Claude Legrand", "Antoine-Jean Gros"),
    "verdier": portrait("Jean Antoine Verdier.jpg", "Jean-Antoine Verdier", "André Dutertre"),
    "doumerc": portrait("General Doumerc.jpg", "Jean-Pierre Doumerc", "unknown artist"),
})

# Saltanovka and Ostrovno
PORTRAITS.update({
    "ostermann": portrait("Ostermann-tolstoi.jpg", "Count Alexander Ostermann-Tolstoy", "George Dawe", "1825", "50% 18%"),
    "konovnitsyn": portrait("George Dawe - Portrait of Pyotr P. Konovnitsyn.jpg", "Pyotr Konovnitsyn", "George Dawe", focus="50% 18%"),
    "pahlen": portrait("Peter Graf von der Pahlen.jpg", "Count Peter von der Pahlen", "George Dawe", focus="50% 18%"),
    "paskevich": portrait("Ivan Paskevich.jpg", "Ivan Paskevich", "George Dawe", "1823", "50% 18%"),
    "bakhmetev": portrait("Bahmetyev 3 Alexey Nikolaevich.jpg", "Alexey Bakhmetev", "George Dawe", focus="50% 18%"),
    "delzons": portrait("General Delzons Maitrier - cropped.png", "Alexis Joseph Delzons", "Maitrier", "1830"),
    "bruyere": portrait("Général Jean Pierre Bruguière dit Bruyères.jpg", "Jean-Pierre Bruyère", "unknown artist", small=True),
    "bordessoulle": portrait("Brémond - General Bordessoule.jpg", "Étienne de Bordessoulle", "Jean-François Brémond", "1838"),
})

# The Peninsula's divisional commanders
PORTRAITS.update({
    "ferguson": portrait("Anthony Cardon - Sir Ronald Craufurd Ferguson, M P - B1977.14.9921 - Yale Center for British Art.jpg", "Sir Ronald Craufurd Ferguson", "Anthony Cardon", "1810", "50% 18%"),
    "spencer": portrait("WP Brent Spencer.jpg", "Sir Brent Spencer", "unknown artist", None, "50% 18%"),
    "loison": portrait("Général Louis Henri Loison.jpg", "Louis Henri Loison", "unknown artist", None, "50% 18%"),
    "cole": portrait("Sir Galbraith Lowry Cole by William Dyce.jpg", "Sir Lowry Cole", "William Dyce", None, "50% 18%"),
    "lumley": portrait("Sir William Lumley (1769-1850).jpg", "Sir William Lumley", "Thomas Lawrence", None, "50% 18%"),
    "zayas": portrait("El general José Pascual de Zayas y Chacón, por Vicente López.jpg", "José Pascual de Zayas", "Vicente López", "c. 1818", "50% 18%"),
    "ballesteros": portrait("Ballesteros, PA02569.jpg", "Francisco Ballesteros", "unknown artist", None, "50% 18%"),
    "gazan": portrait("Honoré Théodore Maxime Gazan de la Peyrière.png", "Honoré Gazan", "Aubry", "1804", "50% 18%"),
    "baird": portrait("Sir David Baird, 3rd Bt by Southwell Brothers.jpg", "Sir David Baird", "Southwell Brothers", None, "50% 18%"),
    "hope": portrait("Henry Raeburn (1756-1823) - General Sir John Hope, 4th Earl of Hopetoun, GCB - CUPMS-1998.98 - County Buildings (West Section) St Catherine's Street, Cupar.jpg", "Sir John Hope", "Henry Raeburn", None, "50% 18%"),
    "paget_edward": portrait("Martin Archer Shee (1769-1850) - Sir Edward Paget (1775–1849), General - 1138 - Government Art Collection.jpg", "Sir Edward Paget", "Martin Archer Shee", None, "50% 18%"),
    "fraser": portrait("Alexander Mackenzie Fraser.jpg", "Alexander Mackenzie Fraser", "after Henry Raeburn", None, "50% 18%"),
    "merle": portrait("Pierre Hugues Victoire Merle (1766-1830).jpg", "Pierre Hugues Victoire Merle", "unknown artist", None, "50% 18%"),
    "mermet": portrait("Julien Auguste Joseph Mermet.jpg", "Julien Mermet", "unknown artist", None, "50% 18%"),
    "lahoussaye": portrait("Armand Lebrun de La Houssaye (1768-1846) Col.jpg", "Armand Lebrun de La Houssaye", "unknown artist", None, "50% 18%"),
    "sherbrooke": portrait("John Coape Sherbrooke.jpg", "Sir John Sherbrooke", "Robert Field", None, "50% 18%"),
    "ruffin": portrait("François Amable Ruffin.jpg", "François Amable Ruffin", "unknown artist", None, "50% 18%"),
    "villatte": portrait("Général Eugène Casimir Villatte.png", "Eugène-Casimir Villatte", "unknown artist", None, "50% 18%", small=True),
    "cotton": portrait("Portrait of General Stapleton Cotton, Viscount & Baron Combermere, G.C.B. (4671422).jpg", "Sir Stapleton Cotton", "Joseph John Jenkins", "1833", "50% 18%"),
    "clausel": portrait("Clausel, PA03433.jpg", "Bertrand Clausel", "Antoine Maurin", "1851", "50% 18%"),
    "bonet": portrait("Jean Pierre François Bonet (1768-1857).jpg", "Jean-Pierre-François Bonet", "unknown artist", None, "50% 18%"),
    "ferey": portrait("Claude François Ferey, baron de Rosengath (1771-1812).jpg", "Claude François Ferey", "F. G. Weitsch", "1808", "50% 18%"),
    "graham": portrait("Thomas Graham (1748–1843), Baron Lynedoch by Thomas Lawrence 1.jpg", "Sir Thomas Graham", "Thomas Lawrence", "1817", "50% 18%"),
    "morillo": portrait("Pablo-morillo.jpg", "Pablo Morillo", "Horace Vernet", None, "50% 18%"),
    "dalhousie": portrait("George Ramsay, 9th Earl of Dalhousie, from the National Gallery of Canada (cropped).jpg", "The Earl of Dalhousie", "unknown artist", None, "50% 18%"),
    "conroux": portrait("Nicolas François Conroux.jpg", "Nicolas François Conroux", "Jean-Baptiste Wicar", None, "50% 18%"),
    "darmagnac": portrait("Général Jean Barthélémy Claude Toussaint Darmagnac.png", "Jean Barthélemy Darmagnac", "unknown artist", None, "50% 18%", small=True),
})

# Polotsk
PORTRAITS.update({
    "saint_cyr": portrait("Laurent de Gouvion-Saint-Cyr.jpg", "Laurent Gouvion Saint-Cyr", "Horace Vernet", "1821", "50% 16%"),
    "deroy": portrait("Le général Bernhard Erasmus von Deroy (F. Hanfstaengl, 1829).jpg", "Bernhard Erasmus von Deroy", "Franz Hanfstaengl", "1829"),
    "wrede": portrait("Karl Philipp Wrede.jpg", "Karl Philipp von Wrede", "Franz Hanfstaengl", "1828"),
    "maison": portrait("Maison, Nicolas-Joseph.jpg", "Nicolas Joseph Maison", "Alois Senefelder", small=True),
    "corbineau": portrait("Lieutenant-général Corbineau.jpg", "Jean-Baptiste Corbineau", "unknown artist", "c. 1830"),
    "yashvil": portrait("Yashvil LM.jpg", "Prince Lev Yashvil", "George Dawe", focus="50% 18%"),
    "helfreich": portrait("Gelfrejh Bogdan Borisovich.jpg", "Bogdan von Helfreich", "George Dawe", focus="50% 18%"),
})

# Tarutino and Maloyaroslavets
PORTRAITS.update({
    "bennigsen": portrait("PPN663944481 Bildnis von Levin August Gottlieb Bennigsen (1822).jpg", "Count Levin von Bennigsen", "George Dawe", "1822", "50% 18%"),
    "dokhturov": portrait("Dmitry Sergeyevich Dokhturov.jpg", "Dmitry Dokhturov", "George Dawe", "1819", "50% 18%"),
    "eugene": portrait("Portrait of Prince Eugene de Beauharnais, Viceroy of Italy and Duke of Leuchtenberg.jpg", "Eugène de Beauharnais, Viceroy of Italy", "Andrea Appiani", "1810"),
    "orlov_denisov": portrait("Orlov-Denisov.jpg", "Count Vasily Orlov-Denisov", "workshop of George Dawe", focus="50% 18%"),
    "claparede": portrait("Villain -Michel Marie Claparède (1770-1842) - French General - Peer of France.jpg", "Michel Claparède", "François le Villain", "1835"),
    "broussier": portrait("Général Broussier jean-baptiste.jpg", "Jean-Baptiste Broussier", "Bovinet"),
    "pino": portrait("Domenico Pino.jpg", "Domenico Pino", "unknown artist"),
    "kniaziewicz": portrait("Karol Otto Kniaziewicz 1.PNG", "Karol Kniaziewicz", "unknown artist"),
    "zajaczek": portrait("Le général Zayonchek.png", "Józef Zajączek", "André Dutertre"),
})

# Vyazma and Krasnoi
PORTRAITS.update({
    "miloradovich": portrait("Mikhail Andreevitch Miloradovitch by George Dawe - Suvorov museum.jpg", "Count Mikhail Miloradovich", "George Dawe", focus="50% 18%"),
    "roguet": portrait("François Roguet.jpg", "François Roguet", "unknown artist"),
})

# Borodino
PORTRAITS.update({
    "morand": portrait("Portrait équestre du général Morand.jpg", "Charles-Antoine Morand", "unknown artist"),
    "gerard": portrait("David Etienne Maurice Gerard.jpg", "Étienne Maurice Gérard", "Jacques-Louis David", "1816", "50% 14%"),
    "neverovsky": portrait("Dmitry Petrovich Neverovsky.jpg", "Dmitry Neverovsky", "workshop of George Dawe", focus="50% 18%"),
    "uvarov": portrait("Uvarov Fedor.jpg", "Fyodor Uvarov", "workshop of George Dawe", focus="50% 18%"),
    "depreradovich": portrait("Depreradovich Nikolay Ivanovich.jpg", "Nikolay Depreradovich", "George Dawe", focus="50% 18%"),
    "korff": portrait("Korf Fyodor Karlovich.jpg", "Baron Fyodor Korff", "workshop of George Dawe", focus="50% 18%"),
    "sievers": portrait("Sievers 1 Karl Karlovich.jpg", "Count Karl Sievers", "workshop of George Dawe", focus="50% 18%"),
    "montbrun": portrait("Velyn - Louis-Pierre de Montbrun, comte de l'Empire, né le 30 mars 1771 à Florensac.jpg", "Louis-Pierre Montbrun", "Philippus Velijn"),
    "pajol": portrait("Le Général Pajol (1772-1844).jpg", "Claude-Pierre Pajol", "Charles Formentin"),
    "duka": portrait("Duka Ilya Michailovich.jpg", "Ilya Duka", "George Dawe", focus="50% 18%"),
})

# The army lists' other named commanders, for the roster's head
PORTRAITS.update({
    "massena": portrait("André Masséna (Hersent).jpg", "Marshal André Masséna", "Louis Hersent"),
    "sebastiani": portrait("Sébastiani, Horace - 4.jpg", "Horace Sébastiani", "Jean-Baptiste Paulin Guérin"),
    "kempt": portrait("Sir James Kempt by William Salter.jpg", "Sir James Kempt", "William Salter"),
    "pack": portrait("Sir Denis Pack.jpg", "Sir Denis Pack", "Saunders", "c. 1800", small=True),
    "orange": portrait("Koning Willem II.jpg", "William, Prince of Orange", "Charles Pierre Verhulst", "1817"),
    "ghigny": portrait("Charles Étienne de Ghigny.jpg", "Charles-Étienne de Ghigny", "unknown artist"),
    "schwarzenberg": portrait("Carl Hummel, Fürst Karl Philipp zu Schwarzenberg (um 1816).jpg", "Karl Philipp, Prince Schwarzenberg", "Carl Hummel", "c. 1816"),
    "bianchi": portrait("Vinzenz Ferrerius von Bianchi.jpg", "Friedrich von Bianchi", "unknown artist", small=True),
    "davout": portrait("Louis nicolas davout.jpg", "Marshal Louis-Nicolas Davout", "after Pierre-Claude Gautherot"),
    "murat": portrait("Murat (Gerard).jpg", "Marshal Joachim Murat", "François Gérard"),
    "compans": portrait("Général Jean Dominique Compans (2).jpg", "Jean Dominique Compans", "Forestier", "1820"),
    "dessaix": portrait("Le général Joseph Marie Dessaix.jpg", "Joseph Marie Dessaix", "unknown artist"),
    "tharreau": portrait("Général Jean Victor Tharreau.jpg", "Jean-Victor Tharreau", "Robert Lefèvre"),
    "marchand": portrait("Général Jean Gabriel Marchand.jpg", "Jean-Gabriel Marchand", "unknown artist"),
    "poniatowski": portrait("Prince Józef Poniatowski.jpg", "Prince Józef Poniatowski", "attributed to Jean-Urbain Guérin"),
    "kutuzov": portrait("Kutuzov2 by Daw.jpg", "Field Marshal Mikhail Kutuzov", "George Dawe", "1829", "50% 14%"),
    "barclay": portrait("Barclay de Tolly (Dawe) (cropped).jpg", "Michael Barclay de Tolly", "George Dawe", "1829", "50% 16%"),
    "bagration": portrait("George Dawe - Portrait of General Pyotr Bagration (1765-1812) - Google Art Project.jpg", "Prince Pyotr Bagration", "George Dawe", focus="50% 18%"),
    "raevsky": portrait("Rajevskij N N.jpg", "Nikolay Raevsky", "George Dawe", focus="50% 18%"),
    "eugen_wurttemberg": portrait("Eugen von Württemberg (1788–1857) by Louis de Saint-Aubin - Hermitage.jpg", "Duke Eugen of Württemberg", "Louis de Saint-Aubin"),
    "denisov": portrait("Denisov 7 Vasily Timofeevich.jpg", "Vasily Denisov", "workshop of George Dawe", focus="50% 18%"),
    "vorontsov": portrait("Dawe, Mikhail Vorontsov.jpg", "Mikhail Vorontsov", "George Dawe", focus="50% 18%"),
    "stroganov": portrait("Stroganov P A.jpg", "Pavel Stroganov", "George Dawe", focus="50% 18%"),
    "kutaisov": portrait("Kutaisov.jpg", "Alexander Kutaisov", "George Dawe", focus="50% 18%"),
    "bogdanovsky": portrait("Bogdanovsky Andrey Vasilyevich.jpg", "Andrei Bogdanovsky", "workshop of George Dawe", focus="50% 18%"),
    "reynier": portrait("Jean-Louis-Ébénézer Reynier.png", "Jean Reynier", "unknown artist"),
    "ochs": portrait("Adam ludwig von ochs.jpg", "Adam Ludwig von Ochs", "unknown artist", "1823"),
    "brunswick_1806": portrait("Annetti - Charles William Ferdinand, Duke of Brunswick.png", "Charles William Ferdinand, Duke of Brunswick", "Annetti", "c. 1790"),
    "hohenlohe": portrait("Friedrich Ludwig zu Hohenlohe-Ingelfingen.jpg", "Friedrich Ludwig, Prince of Hohenlohe-Ingelfingen", "Wilhelm Arndt", "c. 1795"),
    "ruchel": portrait("Ernst von Rüchel.jpg", "Ernst von Rüchel", "unknown artist", "c. 1802"),
    "kalckreuth": portrait("Friedrich Adolf Graf von Kalckreuth.jpg", "Friedrich Adolf von Kalckreuth", "unknown artist", "1809"),
    "tauentzien": portrait("Bogislav von Tauentzien.jpg", "Bogislav von Tauentzien", "unknown artist"),
    "louis_ferdinand": portrait("Louis Ferdinand of Prussia.jpg", "Prince Louis Ferdinand of Prussia", "Jean-Laurent Mosnier", "1799"),
})

# The army lists' named commanders, by unit id, with their portraits: shown in the roster beside the army's flag
# when the army is led by one. Written to src/data/commander-portraits.json by running this file.
NAMED_COMMANDERS = {
    "pb-cmd-wellington": "wellington", "anb-cmd-wellington": "wellington", "pb-cmd-picton": "picton",
    "pf-cmd-junot": "junot", "fac-cmd-napoleon": "napoleon", "fac-cmd-ney": "ney", "dbn-cmd-chasse": "chasse",
    "pr15-cmd-blucher": "blucher", "pr06-cmd-blucher": "blucher", "pr15-cmd-zieten": "zieten",
    "sax-cmd-thielmann": "thielmann", "fr-cmd-friant": "friant",
    "pf-cmd-massena": "massena", "pf-cmd-sebastiani": "sebastiani", "anb-cmd-kempt": "kempt", "anb-cmd-pack": "pack",
    "dbn-cmd-orange": "orange", "dbn-cmd-ghigny": "ghigny", "at-cmd-schwarzenberg": "schwarzenberg", "at-cmd-bianchi": "bianchi",
    "fr-cmd-davout": "davout", "fr-cmd-murat": "murat", "fr-cmd-compans": "compans", "fr-cmd-dessaix": "dessaix",
    "fr-cmd-tharreau": "tharreau", "fr-cmd-marchand": "marchand", "gdw-cmd-poniatowski": "poniatowski",
    "ru-cmd-platov": "platov", "ru-cmd-kutuzov": "kutuzov", "ru-cmd-barclay": "barclay", "ru-cmd-bagration": "bagration", "ru-cmd-raevsky": "raevsky",
    "ru-cmd-eugene-wurttemberg": "eugen_wurttemberg", "ru-cmd-denisov": "denisov", "ru-cmd-vorontsov": "vorontsov",
    "ru-cmd-stroganov": "stroganov", "ru-cmd-kutaisov": "kutaisov", "ru-cmd-bogdanovsky": "bogdanovsky",
    "sax-cmd-reynier": "reynier", "sax-cmd-lecoq": "lecoq", "wp-cmd-von-ochs": "ochs", "pr06-cmd-brunswick": "brunswick_1806",
    "pr06-cmd-hohenlohe": "hohenlohe", "pr06-cmd-ruchel": "ruchel", "pr06-cmd-kalckreuth": "kalckreuth",
    "pr06-cmd-tauentzien": "tauentzien", "pr06-cmd-louisferdinand": "louis_ferdinand",
}


# Each campaign's chief commanders, shown with their portraits on its card in the Historical forces list.
# Written to src/data/battles/campaign-commanders.json by running this file.
PORTRAITS.update({
    "bernadotte": portrait("Charles XIV John as Crown Prince of Sweden - François Gérard.jpg", "Jean-Baptiste Bernadotte, Crown Prince of Sweden", "after François Gérard", focus="50% 18%"),
})
CAMPAIGN_COMMANDERS = {
    "peninsular-war": [("Wellington", "wellington"), ("Moore", "moore"), ("Soult", "soult"), ("Masséna", "massena")],
    "russia-1812": [("Napoleon", "napoleon"), ("Kutuzov", "kutuzov"), ("Barclay de Tolly", "barclay"), ("Bagration", "bagration")],
    "liberation-1813": [("Napoleon", "napoleon"), ("Blücher", "blucher"), ("Schwarzenberg", "schwarzenberg"), ("Bernadotte", "bernadotte")],
    "france-1814": [("Napoleon", "napoleon"), ("Blücher", "blucher"), ("Schwarzenberg", "schwarzenberg"), ("Marmont", "marmont")],
    "hundred-days": [("Napoleon", "napoleon"), ("Wellington", "wellington"), ("Blücher", "blucher"), ("Ney", "ney")],
}


def write_campaigns():
    import json
    from pathlib import Path
    out = {c: [{"name": name, **({"portrait": PORTRAITS[key]} if key in PORTRAITS else {})} for name, key in people]
           for c, people in CAMPAIGN_COMMANDERS.items()}
    path = Path(__file__).resolve().parents[2] / "src" / "data" / "battles" / "campaign-commanders.json"
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n")
    print(f"{len(out)} campaigns' commanders")


def write_named():
    import json
    from pathlib import Path
    import copy
    import local_images
    out = {unit: copy.deepcopy(PORTRAITS[key]) for unit, key in sorted(NAMED_COMMANDERS.items()) if key in PORTRAITS}
    # The site's own copies, where npm run localise:images has made them
    local_images._walk(out, "portraits")
    path = Path(__file__).resolve().parents[2] / "src" / "data" / "commander-portraits.json"
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n")
    print(f"{len(out)} named commanders with portraits")


# 1813 forces' commanders
FORCE_PORTRAITS.update({
    "mockern-cavalry": "bruyere", "mockern-roth": "berg",
    "lutzen-girard": "girard", "lutzen-marchand": "marchand", "lutzen-berg": "berg", "lutzen-eugen": "eugen_wurttemberg",
    "grossbeeren-lecoq": "lecoq", "grossbeeren-durutte": "durutte",
    "wartenburg-morand": "morand", "wartenburg-yorck": "yorck",
    "dennewitz-morand": "morand", "dennewitz-durutte": "durutte", "dennewitz-lecoq": "lecoq", "dennewitz-bulow": "bulow",
    "katzbach-yorck": "yorck", "katzbach-maison": "maison", "katzbach-sebastiani": "sebastiani", "katzbach-sacken": "sacken",
    "katzbach-xi-cavalry": "gerard",
    "reichenbach-durutte": "durutte", "reichenbach-eugen": "eugen_wurttemberg", "reichenbach-latour-maubourg": "latour_maubourg",
    "mockern-leipzig-compans": "compans", "mockern-leipzig-yorck": "yorck", "mockern-leipzig-delmas": "delmas",
    "luckau-bulow": "bulow",
    "hanau-old-guard": "friant", "hagelberg-girard": "girard", "hagelberg-hirschfeld": "hirschfeld",
    "mockern-yorck": "yorck", "lutzen-yorck": "yorck", "bautzen-yorck": "yorck", "bautzen-kleist": "kleist",
    "mockern-bulow": "bulow", "grossbeeren-bulow": "bulow", "lutzen-blucher": "blucher", "bautzen-blucher": "blucher",
})


# 1813's commanders, filled in across the campaign: public-domain portraits only (the CC BY-SA ones of Pacthod,
# Souham, Dumoustier and Barrois are left out, as a portrait here carries no licence to credit)
PORTRAITS.update({
    "puthod": portrait("Jacques Pierre Louis Marie Joseph Puthod.jpg", "Jacques-Pierre-Louis Puthod", "unknown artist"),
    "bertrand": portrait("General Henri Gatien, count Bertrand by Paul Delaroche.png", "Henri-Gatien Bertrand", "Paul Delaroche", "c. 1840", "50% 18%"),
    "delmas": portrait("Delmas.jpg", "Antoine Guillaume Delmas", "19th-century engraving"),
    "franquemont": portrait("Comte Frederic v. Franquemont.jpg", "Friedrich von Franquemont", "unknown artist"),
    "charpentier": portrait("Comte général Henri François Marie Charpentier (1769-1831).jpg", "Henri François Marie Charpentier", "unknown artist"),
    "raglovich": portrait("Barbara Krafft - Generalleutnant Clemens Freiherr von Raglovich (ca.1813).jpg", "Clemens von Raglovich", "Barbara Krafft", "c. 1813"),
    "fontanelli": portrait("PORTRAIT OF ACHILLE FONTANELLI.PNG", "Achille Fontanelli", "Andrea Appiani"),
    "dombrowski": portrait("Jan Henryk Dąbrowski 1.PNG", "Jan Henryk Dąbrowski", "unknown artist", focus="50% 18%"),
    "ricard": portrait("Etienne Pierre Sylvestre Ricard.jpg", "Étienne Pierre Sylvestre Ricard", "from Panckoucke's portraits of French generals", "1818"),
    "chaplitz": portrait("Chaplits Yefim Ignatyevich.jpg", "Yefim Chaplits", "workshop of George Dawe", focus="50% 18%"),
    "insov": portrait("Inzov Ivan Nikitich.jpg", "Ivan Inzov", "workshop of George Dawe", focus="50% 18%"),
    "emmanuel": portrait("EmmanuelGA.jpg", "Georgi Emmanuel", "George Dawe", focus="50% 18%"),
    "st_priest": portrait("Saint-Priest E F.jpg", "Guillaume Emmanuel de Saint-Priest", "George Dawe", focus="50% 18%"),
    "guilleminot": portrait("Le général Guilleminot (1774-1840) vers 1823.jpg", "Armand Charles Guilleminot", "Louise Adélaïde Desnos", "1843"),
    "arrighi": portrait("Jean-Thomas Arrighi de Casanova.jpg", "Jean-Toussaint Arrighi de Casanova", "unknown artist"),
    "dubreton": portrait("J. L. Dubreton Lieut. Général, Pair de France (BM 1929,0608.24).jpg", "Jean-Louis Dubreton", "unknown artist", focus="50% 25%"),
    "nansouty": portrait("Etienne-Marie-Antoine Champion de Nansouty.jpg", "Étienne de Nansouty", "L. Lanta, engraved by Paul Petit"),
    "mensdorff": portrait("Emanuel Graf Mensdorff-Pouilly.jpg", "Emmanuel von Mensdorff-Pouilly", "Ferdinand Georg Waldmüller", "1839"),
    "rochambeau": portrait("Donatien de Rochambeau.jpg", "Donatien de Rochambeau", "unknown artist"),
    "ilarion_vasilchikov": portrait("I.I. Vasilchikov.JPG", "Illarion Vasilchikov", "photograph by Ivan Gudovsky", "1850s"),
    "brenier": portrait("Antoine François Brenier de Montmorand.jpg", "Antoine-François Brenier", "unknown artist"),
    "normann": portrait("Karl von Normann-Ehrenfels.jpg", "Karl von Normann-Ehrenfels", "unknown artist"),
    "beaumont": portrait("Louis Chrétien Carrière de Beaumont.jpg", "Louis Chrétien Carrière de Beaumont", "unknown artist"),
    "lorencz": portrait("Guillaume Latrille de Lorencez.jpg", "Guillaume Latrille de Lorencez", "unknown artist"),
    "brayer": portrait("Général Brayer Michel Sylvestre.jpg", "Michel Sylvestre Brayer", "unknown artist"),
    "dermoncourt": portrait("Dermoncourt.jpg", "Paul Ferdinand Dermoncourt", "unknown artist"),
    "gablenz": portrait("Heinrich Adolf Freiherr von Gablenz.jpg", "Heinrich Adolph von Gablenz", "Ferdinand von Rayski", "1841"),
    "spleny": portrait("Gabriel-splenyi-Mihalay.jpg", "Gabriel Splényi", "Maximilian Mändl", "1897"),
    "zeschau": portrait("Heinrich Wilhelm von Zeschau als Vrijmetselaar.jpg", "Heinrich Wilhelm von Zeschau", "unknown artist", "1866", small=True),
    "shcherbatov": portrait("Scherbatov 1 Alexey Grigoryevich.jpg", "Alexei Shcherbatov", "George Dawe", focus="50% 18%"),
    "olsufiev": portrait("Olsufjev 1 Zahar Dmitrievich.jpg", "Zakhar Olsufiev", "workshop of George Dawe", focus="50% 18%"),
    "bessieres": portrait("Reisener - Portrait du maréchal Jean-Baptiste Bessières, duc d'Istries (1768-1813).jpg", "Marshal Jean-Baptiste Bessières", "Henri-François Riesener", focus="50% 15%"),
    "winzingerode": portrait("Vinzingerode.jpg", "Ferdinand von Wintzingerode", "workshop of George Dawe", focus="50% 18%"),
    "kaptsevich": portrait("Kaptzevich Petr.jpg", "Pyotr Kaptsevich", "George Dawe", "1821", "50% 18%"),
})

FORCE_PORTRAITS.update({
    # Already in the gallery
    "bautzen-guard-cavalry": "lefebvre_desnouettes", "reichenbach-guard-cavalry": "lefebvre_desnouettes",
    "katzbach-korff": "korff", "plagwitz-korff": "korff", "bautzen-maison": "maison", "bautzen-morand": "morand",
    "bautzen-compans": "compans", "bautzen-bonet": "bonet", "bautzen-gerard": "gerard", "bautzen-old-guard": "roguet",
    "bautzen-eugen": "eugen_wurttemberg", "bautzen-berg": "berg", "dennewitz-tauentzien": "tauentzien",
    "hanau-sebastiani": "sebastiani", "katzbach-marchand": "marchand", "reichenbach-reinforcements": "miloradovich",
    # Found for 1813
    "bautzen-puthod": "puthod", "plagwitz-puthod": "puthod",
    "bautzen-beaumont": "beaumont", "dennewitz-beaumont": "beaumont", "luckau-cavalry": "beaumont", "wartenburg-beaumont": "beaumont",
    "bautzen-delmas": "delmas", "katzbach-delmas": "delmas",
    "bautzen-franquemont": "franquemont", "dennewitz-franquemont": "franquemont", "wartenburg-franquemont": "franquemont",
    "bautzen-charpentier": "charpentier", "hanau-charpentier": "charpentier", "katzbach-charpentier": "charpentier",
    "bautzen-raglovich": "raglovich", "dennewitz-raglovich": "raglovich",
    "dennewitz-fontanelli": "fontanelli", "wartenburg-fontanelli": "fontanelli",
    "dennewitz-dombrowski": "dombrowski", "mockern-leipzig-dombrowski": "dombrowski",
    "dennewitz-gablenz": "gablenz", "grossbeeren-gablenz": "gablenz",
    "katzbach-ricard": "ricard", "lutzen-ricard": "ricard",
    "bautzen-chaplitz": "chaplitz", "bautzen-shcherbatov": "shcherbatov", "plagwitz-shcherbatov": "shcherbatov", "katzbach-shcherbatov": "shcherbatov",
    "bautzen-insov": "insov", "bautzen-lorencz": "lorencz", "bautzen-emmanuel": "emmanuel", "bautzen-st-priest": "st_priest",
    "dennewitz-guilleminot": "guilleminot", "dennewitz-arrighi": "arrighi", "hanau-dubreton": "dubreton", "hanau-guard-cavalry": "nansouty",
    "hanau-spleny": "spleny", "hanau-mensdorff": "mensdorff", "katzbach-brayer": "brayer", "mockern-leipzig-brayer": "brayer",
    "katzbach-rochambeau": "rochambeau", "katzbach-dermoncourt": "dermoncourt", "katzbach-vasilchikov": "ilarion_vasilchikov",
    "katzbach-olsufiev": "olsufiev", "katzbach-kaptsevich": "kaptsevich", "lutzen-brenier": "brenier",
    "mockern-leipzig-normann": "normann", "rippach-guard-cavalry": "bessieres", "rippach-winzingerode": "winzingerode", "reichenbach-saxons": "zeschau",
    # 1814
    "brienne-guard-cavalry": "lefebvre_desnouettes",
    "la-rothiere-guard-cavalry": "nansouty", "la-rothiere-ricard": "ricard",
    "champaubert-ricard": "ricard", "montmirail-ricard": "ricard", "montmirail-friant": "friant",
    "montmirail-lefebvre-desnouettes": "lefebvre_desnouettes", "chateau-thierry-friant": "friant",
    "chateau-thierry-lefebvre-desnouettes": "lefebvre_desnouettes", "vauchamps-ricard": "ricard", "vauchamps-friant": "friant",
    "vauchamps-lefebvre-desnouettes": "lefebvre_desnouettes", "craonne-friant": "friant", "craonne-charpentier": "charpentier",
    "craonne-pac": "nansouty", "vauchamps-kleist": "kleist", "vauchamps-kaptsevich": "kaptsevich",
    "laon-friant": "friant", "laon-charpentier": "charpentier", "laon-ricard": "ricard", "laon-arrighi": "arrighi",
    "paris-ricard": "ricard", "paris-arrighi": "arrighi", "paris-charpentier": "charpentier",
    "laubressel-brayer": "brayer", "laubressel-leval": "leval",
    "la-rothiere-gyulai": "gyulai", "la-rothiere-olsufiev": "olsufiev", "la-rothiere-vasilchikov": "ilarion_vasilchikov",
    "la-rothiere-wurttemberg": "wurttemberg_crown_prince", "la-rothiere-paskevich": "paskevich",
    "craonne-vasilchikov": "ilarion_vasilchikov", "craonne-stroganov": "stroganov",
    "laon-yorck": "yorck", "laon-kleist": "kleist", "laon-bulow": "bulow",
    "reims-emmanuel": "emmanuel",
    "laubressel-eugen": "eugen_wurttemberg", "bar-sur-aube-eugen": "eugen_wurttemberg", "arcis-sur-aube-eugen": "eugen_wurttemberg",
    "paris-eugen": "eugen_wurttemberg", "brienne-pahlen": "pahlen", "mormant-pahlen": "pahlen", "laubressel-pahlen": "pahlen",
    "bar-sur-aube-pahlen": "pahlen", "arcis-sur-aube-pahlen": "pahlen", "fere-champenoise-pahlen": "pahlen", "paris-pahlen": "pahlen",
    "laon-pac": "nansouty", "reims-ricard": "ricard", "reims-arrighi": "arrighi", "reims-friant": "friant",
    "champaubert-olsufiev": "olsufiev", "montmirail-yorck": "yorck", "chateau-thierry-yorck": "yorck",
    "montmirail-vasilchikov": "ilarion_vasilchikov", "chateau-thierry-vasilchikov": "ilarion_vasilchikov",
})


# The autumn of 1813: Dresden, Kulm and Leipzig
FORCE_PORTRAITS.update({
    "dresden-friant": "friant", "dresden-roguet": "roguet", "dresden-lefebvre-desnouettes": "lefebvre_desnouettes",
    "dresden-dubreton": "dubreton", "dresden-compans": "compans", "dresden-normann": "normann", "dresden-claparede": "claparede",
    "dresden-berthezene": "berthezene", "dresden-pajol": "pajol", "dresden-bordesoulle": "bordessoulle", "dresden-doumerc": "doumerc",
    "dresden-lheritier": "lheritier", "dresden-bianchi": "bianchi", "dresden-pahlen": "pahlen",
    "dresden-raevsky": "raevsky", "dresden-udom": "udom", "dresden-depreradovich": "depreradovich", "dresden-duka": "duka",
    "dresden-kleist": "kleist",
    "kulm-corbineau": "corbineau", "kulm-udom": "udom", "kulm-raevsky": "raevsky", "kulm-eugen": "eugen_wurttemberg",
    "kulm-helfreich": "helfreich", "kulm-depreradovich": "depreradovich", "kulm-duka": "duka", "kulm-bianchi": "bianchi",
    "kulm-kleist": "kleist",
    "leipzig-friant": "friant", "leipzig-roguet": "roguet", "leipzig-lefebvre-desnouettes": "lefebvre_desnouettes", "leipzig-dubreton": "dubreton",
    "leipzig-poniatowski": "poniatowski", "leipzig-maison": "maison", "leipzig-rochambeau": "rochambeau", "leipzig-gerard": "gerard",
    "leipzig-charpentier": "charpentier", "leipzig-marchand": "marchand", "leipzig-bordesoulle": "bordessoulle", "leipzig-doumerc": "doumerc",
    "leipzig-corbineau": "corbineau", "leipzig-pire": "pire", "leipzig-lheritier": "lheritier", "leipzig-morand": "morand",
    "leipzig-fontanelli": "fontanelli", "leipzig-franquemont": "franquemont", "leipzig-bianchi": "bianchi", "leipzig-eugen": "eugen_wurttemberg",
    "leipzig-kleist": "kleist", "leipzig-pahlen": "pahlen", "leipzig-platov": "platov", "leipzig-pisarev": "raevsky", "leipzig-udom": "udom",
    "leipzig-depreradovich": "depreradovich", "leipzig-duka": "duka",
    "leipzig-brayer": "brayer", "leipzig-delmas": "delmas", "leipzig-ricard": "ricard", "leipzig-compans": "compans", "leipzig-normann": "normann",
    "leipzig-guilleminot": "guilleminot", "leipzig-durutte": "durutte", "leipzig-zeschau": "zeschau", "leipzig-dombrowski": "dombrowski",
    "leipzig-saint-priest": "st_priest", "leipzig-olsufiev": "olsufiev", "leipzig-kaptsevich": "kaptsevich", "leipzig-korff": "korff",
    "leipzig-sacken": "sacken", "leipzig-vasilchikov": "ilarion_vasilchikov", "leipzig-yorck": "yorck", "leipzig-bulow": "bulow",
    "leipzig-vorontsov": "vorontsov", "leipzig-wintzingerode-cavalry": "winzingerode", "leipzig-stroganov": "stroganov",
    "leipzig-paskevich": "paskevich", "leipzig-chaplitz": "chaplitz",    "liebertwolkwitz-poniatowski": "poniatowski", "liebertwolkwitz-dubreton": "dubreton", "liebertwolkwitz-maison": "maison",
    "liebertwolkwitz-rochambeau": "rochambeau", "liebertwolkwitz-lheritier": "lheritier", "liebertwolkwitz-eugen": "eugen_wurttemberg",
    "liebertwolkwitz-pahlen": "pahlen", "liebertwolkwitz-kleist": "kleist",
})

# Löwenberg's and Goldberg's forces are the Katzbach's, Plagwitz's and Dresden's, days apart: their commanders' portraits too
for _k, _v in list(FORCE_PORTRAITS.items()):
    for _from, _to in (("katzbach-", ("lowenberg-", "goldberg-")), ("plagwitz-", ("lowenberg-", "goldberg-")), ("dresden-", ("lowenberg-",))):
        if _k.startswith(_from):
            for _t in _to:
                FORCE_PORTRAITS.setdefault(_t + _k[len(_from):], _v)



# ================================================================ The American Civil War
# Portraits of the war's generals: wartime photographs, most from Mathew Brady's studio, in the Library of Congress and
# the National Archives; each the lead image of the general's Wikipedia article, checked public domain on Commons.
PORTRAITS.update({
    "acw_mcdowell": portrait("Portrait of Maj. Gen. Irvin McDowell, officer of the Federal Army.jpg", "Irvin McDowell", "Mathew Brady", "1860–1865", focus="50% 25%"),
    "acw_je_johnston": portrait("Joseph Johnston (4x5 cropped).jpg", "Joseph E. Johnston", "unknown photographer", focus="50% 25%"),
    "acw_beauregard": portrait("Gen. Pierre Gustave Toutant de Beauregard, C.S.A - NARA - 528596.jpg", "P. G. T. Beauregard", "Mathew Brady", "1860–1865", focus="50% 25%"),
    "acw_lyon": portrait("Brigadier General Nathaniel Lyon, commander of the Federal forces at Wilson's Creek.jpg", "Nathaniel Lyon", "unknown photographer", "c. 1861", focus="50% 25%"),
    "acw_mcculloch": portrait("B McCulloch civ ACW.jpg", "Ben McCulloch", "unknown photographer", focus="50% 25%"),
    "acw_price": portrait("Sterling Price.jpg", "Sterling Price", "unknown photographer", "1860–1870", focus="50% 25%"),
    "acw_thomas": portrait("George Henry Thomas - Brady-Handy.jpg", "George H. Thomas", "Mathew Brady", "1855–1865", focus="50% 25%"),
    "acw_gb_crittenden": portrait("George Bibb Crittenden published by E. & H.T. Anthony.jpg", "George B. Crittenden", "E. & H. T. Anthony", "c. 1862", focus="50% 25%"),
    "acw_grant": portrait("Ulysses S. Grant 1870-1880 (cropped).jpg", "Ulysses S. Grant", "Mathew Brady", "1870–1880", focus="50% 25%"),
    "acw_floyd": portrait("John Buchanan Floyd.jpg", "John B. Floyd", "Mathew Brady", "1855–1865", focus="50% 25%"),
    "acw_buckner": portrait("Simon Bolivar Buckner Sr.jpg", "Simon B. Buckner", "unknown photographer", "1860–1870", focus="50% 25%"),
    "acw_pillow": portrait("General Gideon Johnson Pillow.jpg", "Gideon J. Pillow", "unknown photographer", "c. 1870", focus="50% 25%"),
    "acw_curtis": portrait("SamuelCurtis01.jpg", "Samuel R. Curtis", "unknown photographer", "c. 1864", focus="50% 25%"),
    "acw_van_dorn": portrait("Gen. Earl Van Dorn.jpg", "Earl Van Dorn", "unknown photographer", "c. 1862", focus="50% 25%"),
    "acw_shields": portrait("James Shields - Brady-Handy.jpg", "James Shields", "Mathew Brady", "1865–1880", focus="50% 25%"),
    "acw_kimball": portrait("NKimball.jpg", "Nathan Kimball", "unknown photographer", focus="50% 25%", small=True),
    "acw_jackson": portrait("Jackson-Stonewall-LOC.jpg", "Thomas J. \"Stonewall\" Jackson", "unknown photographer", "1863", focus="50% 25%"),
    "acw_as_johnston": portrait("ASJohnston.jpg", "Albert Sidney Johnston", "unknown photographer", focus="50% 25%"),
    "acw_buell": portrait("Don Carlos Buell.jpg", "Don Carlos Buell", "unknown photographer", "1855–1865", focus="50% 25%"),
    "acw_banks": portrait("Nathaniel Prentice Banks - Brady-Handy (cropped).jpg", "Nathaniel P. Banks", "Mathew Brady", "1865–1880", focus="50% 25%"),
    "acw_mcclellan": portrait("George B McClellan - retouched, cropped.jpg", "George B. McClellan", "Mathew Brady", "1861", focus="50% 25%"),
    "acw_lee": portrait("Robert Edward Lee (3x4 cropped).jpg", "Robert E. Lee", "Julian Vannerson", focus="50% 25%"),
    "acw_sherman": portrait("Gen. William T. Sherman - NARA - 525970.jpg", "William T. Sherman", "Mathew Brady", "1860–1865", focus="50% 25%"),
    "acw_tyler": portrait("General Daniel Tyler USA.jpg", "Daniel Tyler", "unknown photographer", "1862–1864", focus="50% 25%"),
    "acw_hunter": portrait("David Hunter.jpg", "David Hunter", "unknown photographer", focus="50% 25%"),
    "acw_heintzelman": portrait("Samuel P. Heintzelman, Major General (cropped).jpg", "Samuel P. Heintzelman", "unknown photographer", "1860–1865", focus="50% 25%"),
    "acw_miles": portrait("Dixon S. Miles.jpg", "Dixon S. Miles", "unknown photographer", "1860–1862", focus="50% 25%"),
    "acw_sigel": portrait("Franz Sigel.jpg", "Franz Sigel", "unknown photographer", "c. 1861", focus="50% 25%"),
    "acw_mcclernand": portrait("John A. McClernand(01085v).jpg", "John A. McClernand", "Mathew Brady", "1861–1865", focus="50% 25%"),
    "acw_cf_smith": portrait("Gen. Charles F. Smith - NARA - 528469 cropped.jpg", "Charles F. Smith", "unknown photographer", focus="50% 25%"),
    "acw_lew_wallace": portrait("Lewis Wallace.jpg", "Lew Wallace", "unknown photographer", "c. 1865", focus="50% 25%"),
    "acw_jc_davis": portrait("Maj. Gen. Jefferson C. Davis LOC cwpb.06880 (cropped).jpg", "Jefferson C. Davis", "unknown photographer", "1860–1870", focus="50% 25%"),
    "acw_carr": portrait("Eugene A. Carr, Brigadier General U.S.A., Brevet Major General U.S.A (cropped).jpg", "Eugene A. Carr", "Wittick and Son", "1861–1865", focus="50% 25%"),
    "acw_pike": portrait("Albert Pike - Brady-Handy.jpg", "Albert Pike", "Mathew Brady", "1865–1880", focus="50% 25%"),
    "acw_whl_wallace": portrait("WHL Wallace.jpg", "W. H. L. Wallace", "unknown photographer", focus="50% 25%"),
    "acw_hurlbut": portrait("Stephen A. Hurlbut - Brady-Handy.jpg", "Stephen A. Hurlbut", "Mathew Brady", "1870–1880", focus="50% 25%"),
    "acw_prentiss": portrait("General Benjamin Prentiss.jpg", "Benjamin M. Prentiss", "unknown photographer", focus="50% 25%"),
    "acw_amd_mccook": portrait("Alexander McDowell McCook.jpg", "Alexander McD. McCook", "Mathew Brady", "1860–1865", focus="50% 25%"),
    "acw_nelson": portrait("William Nelson.jpg", "William Nelson", "unknown photographer", "1860–1862", focus="50% 25%"),
    "acw_tl_crittenden": portrait("Thomas Leonidas Crittenden - Brady-Handy.jpg", "Thomas L. Crittenden", "Mathew Brady", "1855–1865", focus="50% 25%"),
    "acw_tj_wood": portrait("Thomas J Wood.jpg", "Thomas J. Wood", "unknown photographer", "1860–1870", focus="50% 25%"),
    "acw_clark": portrait("Charles Clark.jpg", "Charles Clark", "unknown photographer", focus="50% 25%"),
    "acw_cheatham": portrait("Benjamin F. Cheatham 05989v.jpg", "Benjamin F. Cheatham", "unknown photographer", "1860–1865", focus="50% 25%"),
    "acw_ruggles": portrait("DRuggles.jpg", "Daniel Ruggles", "Mathew Brady", focus="50% 25%"),
    "acw_withers": portrait("JMWithersCIV.jpg", "Jones M. Withers", "unknown photographer", "1814–1890", focus="50% 25%"),
    "acw_hardee": portrait("William J. Hardee.jpg", "William J. Hardee", "unknown photographer", focus="50% 25%"),
    "acw_breckinridge": portrait("John C. Breckinridge 1860 portrait (3x4 cropped).jpg", "John C. Breckinridge", "Mathew Brady", "1865–1880", focus="50% 25%"),
    "acw_forrest": portrait("Nathan B. Forrest - LOCc.jpg", "Nathan Bedford Forrest", "T. J. Selby", "1862–1865", focus="50% 25%"),
    "acw_ewell": portrait("Richard S Ewell.png", "Richard S. Ewell", "unknown photographer", "1860–1870", focus="50% 25%"),
    "acw_casey": portrait("Silas Casey.jpg", "Silas Casey", "unknown photographer", focus="50% 25%"),
    "acw_couch": portrait("Darius N. Couch - Brady-Handy.jpg", "Darius N. Couch", "Mathew Brady", "1860–1865", focus="50% 25%"),
    "acw_kearny": portrait("Philip Kearny,jr.jpg", "Philip Kearny", "unknown photographer", focus="50% 25%", small=True),
    "acw_hooker": portrait("Joseph Hooker - Brady-Handy--restored.jpg", "Joseph Hooker", "unknown photographer", "1861–1865", focus="50% 25%"),
    "acw_sedgwick": portrait("John Sedgwick.png", "John Sedgwick", "Mathew Brady", focus="50% 25%"),
    "acw_richardson": portrait("IBRichardson.jpg", "Israel B. Richardson", "unknown photographer", "1860–1862", focus="50% 25%"),
    "acw_longstreet": portrait("James Longstreet.jpg", "James Longstreet", "unknown photographer", "1914", focus="50% 25%"),
    "acw_dh_hill": portrait("Hill Daniel Harvey.jpg", "D. H. Hill", "George S. Cook", "1861–1865", focus="50% 25%"),
    "acw_huger": portrait("Benjamin Huger.jpg", "Benjamin Huger", "unknown photographer", "1860–1870", focus="50% 25%"),
    "acw_whiting": portrait("William H.C. Whiting.jpg", "W. H. C. Whiting", "unknown photographer", "1861–1865", focus="50% 25%"),
    "acw_bragg": portrait("Braxton Bragg.jpg", "Braxton Bragg", "unknown photographer", "1861–1865", focus="50% 25%"),
    "acw_hood": portrait("Lt. Gen. John B. Hood.jpg", "John Bell Hood", "unknown photographer", focus="50% 25%"),
    "acw_polk": portrait("Portrait of General Leonidas Polk, C.S.A.jpg", "Leonidas Polk", "Theodore Lilienthal", focus="50% 25%"),
    "acw_sumner": portrait("Edwin Vose Sumner 1.png", "Edwin V. Sumner", "Mathew Brady", "1860–1863", focus="50% 25%"),
    "acw_keyes": portrait("Erasmus D. Keyes - Brady-Handy.jpg", "Erasmus D. Keyes", "Mathew Brady", "1860–1865", focus="50% 25%"),
    "acw_fremont": portrait("John Charles Fremont Oval.png", "John C. Frémont", "unknown photographer", "1856", focus="50% 25%"),
    "acw_blenker": portrait("General Blenker.jpg", "Louis Blenker", "unknown photographer", "1861", focus="50% 25%"),
    "acw_eb_tyler": portrait("Gen-ebtyler.jpg", "Erastus B. Tyler", "unknown photographer", "1861–1865", focus="50% 25%"),
    "acw_porter": portrait("Major General Fitz-John Porter, half-length portrait.jpg", "Fitz John Porter", "unknown photographer", "1860–1870", focus="50% 25%"),
    "acw_morell": portrait("GWMorell.jpg", "George W. Morell", "unknown photographer", "1861–1865", focus="50% 25%", small=True),
    "acw_sykes": portrait("GenGS.jpg", "George Sykes", "Mathew Brady", "1860–1865", focus="50% 25%"),
    "acw_mccall": portrait("GAMcCall.jpg", "George A. McCall", "unknown photographer", "c. 1862", focus="50% 25%", small=True),
    "acw_slocum": portrait("Henry Warner Slocum (cropped).jpg", "Henry W. Slocum", "Mathew Brady", "1861–1865", focus="50% 25%"),
    "acw_cooke": portrait("Gen. Philip St. G. Cooke (cropped).jpg", "Philip St. George Cooke", "unknown photographer", focus="50% 25%"),
    "acw_french": portrait("William H. French - Brady-Handy.jpg", "William H. French", "Mathew Brady", "1855–1865", focus="50% 25%"),
    "acw_ap_hill": portrait("Image of Lieutenant General A.P. Hill.jpg", "A. P. Hill", "unknown photographer", focus="50% 25%"),
    "acw_magruder": portrait("John B Magruder.jpg", "John B. Magruder", "unknown photographer", "1861–1865", focus="50% 25%", small=True),
    "acw_holmes": portrait("THHolmes.jpg", "Theophilus H. Holmes", "unknown photographer", "1861–1865", focus="50% 25%"),
    "acw_mclaws": portrait("Lafayette McLaws, seated.jpg", "Lafayette McLaws", "unknown photographer", focus="50% 25%"),
    "acw_dr_jones": portrait("David R. Jones.jpg", "David R. Jones", "unknown photographer", focus="50% 25%"),
    "acw_hunt": portrait("Henry Jackson Hunt - Brady-Handy.jpg", "Henry J. Hunt", "Mathew Brady", "1860–1865", focus="50% 25%"),
    "acw_williams": portrait("Alpheus S. Williams.jpg", "Alpheus S. Williams", "Mathew Brady", "1860–1865", focus="50% 25%"),
    "acw_augur": portrait("Christopher C. Augur - Brady-Handy.jpg", "Christopher C. Augur", "Mathew Brady", "1860–1865", focus="50% 25%"),
    "acw_ricketts": portrait("James B. Ricketts - Brady-Handy.jpg", "James B. Ricketts", "Mathew Brady", "1855–1865", focus="50% 25%"),
    "acw_winder": portrait("Charles Sidney Winder.jpg", "Charles S. Winder", "unknown photographer", focus="50% 25%"),
    "acw_pope": portrait("GenJohnPope.jpeg", "John Pope", "unknown photographer", "1861–1865", focus="50% 25%"),
    "acw_king": portrait("Rufus King Civil War General - Brady-Handy.jpg", "Rufus King", "Mathew Brady", "1855–1865", focus="50% 25%"),
    "acw_reynolds": portrait("GenJFRenyolds.jpg", "John F. Reynolds", "unknown photographer", "1847–1861", focus="50% 25%"),
    "acw_butterfield": portrait("Daniel Butterfield.jpg", "Daniel Butterfield", "unknown photographer", focus="50% 25%"),
    "acw_reno": portrait("Reno, Jesse Lee, 1823-1862 LCCN2002707168.jpg", "Jesse L. Reno", "unknown photographer", focus="50% 25%"),
    "acw_stuart": portrait("General Jeb Stuart) - Gurney & Son, photo, N.Y LCCN2014646250.jpg", "J. E. B. Stuart", "unknown photographer", "1861–1864", focus="50% 25%"),
    "acw_kemper": portrait("James L Kemper.jpg", "James L. Kemper", "unknown photographer", "1861–1865", focus="50% 25%"),
    "acw_wilcox": portrait("CMWilcoxCSAright.jpg", "Cadmus M. Wilcox", "unknown photographer", "1861–1865", focus="50% 25%"),
    "acw_rh_anderson": portrait("Lieutenant General Richard H. Anderson.png", "Richard H. Anderson", "unknown photographer", "1917", focus="50% 25%"),
    "acw_sd_lee": portrait("SDLee.jpg", "Stephen D. Lee", "unknown photographer", "1861–1865", focus="50% 25%"),
    "acw_buford": portrait("John Buford.jpg", "John Buford", "Mathew Brady", focus="50% 25%"),
    "acw_doubleday": portrait("Doubledayo.jpg", "Abner Doubleday", "Mathew Brady", "1855–1865", focus="50% 25%"),
    "acw_meade": portrait("George Meade - Brady-Handy.jpg", "George G. Meade", "Mathew Brady", "1855–1865", focus="50% 25%"),
    "acw_wf_smith": portrait("GenWFSmith.jpg", "William F. Smith", "unknown photographer", focus="50% 25%"),
    "acw_willcox": portrait("Orlando B. Willcox - Brady-Handy.jpg", "Orlando B. Willcox", "Mathew Brady", "1855–1865", focus="50% 25%"),
    "acw_sturgis": portrait("Samuel D. Sturgis - Brady-Handy (cropped).jpg", "Samuel D. Sturgis", "Mathew Brady", "1855–1865", focus="50% 25%"),
    "acw_rodman": portrait("IPRodman.jpg", "Isaac P. Rodman", "unknown photographer", "1861–1865", focus="50% 25%", small=True),
    "acw_scammon": portrait("EPScammon.jpg", "Eliakim P. Scammon", "unknown photographer", "1861–1865", focus="50% 25%", small=True),
    "acw_gs_greene": portrait("George S. Greene.jpg", "George S. Greene", "Mathew Brady", focus="50% 25%"),
    "acw_pleasonton": portrait("Alfred Pleasonton.jpg", "Alfred Pleasonton", "Mathew Brady", "1860–1865", focus="50% 25%"),
    "acw_jg_walker": portrait("John George Walker.png", "John G. Walker", "unknown photographer", "c. 1862", focus="50% 25%"),
    "acw_lawton": portrait("Alexander Robert Lawton.jpg", "Alexander R. Lawton", "unknown photographer", "1860–1870", focus="50% 25%"),
    "acw_burnside": portrait("Ambrose Burnside - retouched.jpg", "Ambrose E. Burnside", "Mathew Brady", "1865–1880", focus="50% 25%"),
    "acw_cox": portrait("Jacob Dolson Cox Brady-Handy.jpg", "Jacob D. Cox", "Mathew Brady", "1870–1880", focus="50% 25%"),
    "acw_rosecrans": portrait("GenWmSRosecrans.jpg", "William S. Rosecrans", "Mathew Brady", "1860–1865", focus="50% 25%"),
    "acw_stanley": portrait("David Sloane Stanley head.jpg", "David S. Stanley", "unknown photographer", focus="50% 25%"),
    "acw_cs_hamilton": portrait("Charles Smith Hamilton.png", "Charles S. Hamilton", "unknown photographer", focus="50% 25%"),
    "acw_ta_davies": portrait("T A Davies UA ACW.JPG", "Thomas A. Davies", "unknown photographer", focus="50% 25%", small=True),
    "acw_mckean": portrait("T J McKean BGen ACW.JPG", "Thomas J. McKean", "unknown photographer", "1861–1865", focus="50% 25%", small=True),
    "acw_mizner": portrait("John K. Mizner, Lieutenant Colonel, 8th Cavalry, Colonel Brevet Brigadier General, U.S. Volunteers.jpg", "John K. Mizner", "unknown photographer", "c. 1880", focus="50% 25%"),
    "acw_hebert": portrait("Louis Hebert.jpg", "Louis Hébert", "unknown photographer", focus="50% 25%"),
    "acw_maury": portrait("Dabney Herndon Maury 2.jpg", "Dabney H. Maury", "unknown photographer", "1861–1865", focus="50% 25%"),
    "acw_lovell": portrait("Maj. Gen. Mansfield Lovell LOC cwpb.06073 (cropped).jpg", "Mansfield Lovell", "unknown photographer", "1860–1870", focus="50% 25%"),
    "acw_rousseau": portrait("Maj. Gen. Lovell Harrison Rousseau LOC cwpb.07108 (1).jpg", "Lovell H. Rousseau", "unknown photographer", "1860–1870", focus="50% 25%"),
    "acw_js_jackson": portrait("JasSJackson.jpg", "James S. Jackson", "unknown photographer", "1862", focus="50% 25%"),
    "acw_sheridan": portrait("Philip Sheridan 1-restored.jpg", "Philip H. Sheridan", "Mathew Brady", "1860–1865", focus="50% 25%"),
    "acw_rb_mitchell": portrait("Robert Byington Mitchell.jpg", "Robert B. Mitchell", "unknown photographer", focus="50% 25%"),
    "acw_schoepf": portrait("AlbinFSchoepf.jpg", "Albin F. Schoepf", "unknown photographer", "1861–1865", focus="50% 25%"),
    "acw_gilbert": portrait("CCGilbert.jpg", "Charles C. Gilbert", "unknown photographer", focus="50% 25%", small=True),
    "acw_patton_anderson": portrait("James Patton Anderson.jpg", "J. Patton Anderson", "Mathew Brady", "1861–1865", focus="50% 25%"),
    "acw_wheeler": portrait("JWheelerCSAGenseated.jpg", "Joseph Wheeler", "unknown photographer", focus="50% 25%"),
    "acw_mcpherson": portrait("Brady-GeneralMcPherson.jpg", "James B. McPherson", "Mathew Brady", "1862–1864", focus="50% 25%"),
    "acw_gibbon": portrait("John Gibbon.jpg", "John Gibbon", "unknown photographer", "1860–1865", focus="50% 25%"),
    "acw_hancock": portrait("Gen. Winfield S. Hancock - NARA - 529369 (cropped, retouched).jpg", "Winfield S. Hancock", "unknown photographer", "1860–1865", focus="50% 25%"),
    "acw_oo_howard": portrait("Oliver Otis Howard.jpg", "Oliver O. Howard", "Mathew Brady", "1855–1865", focus="50% 25%"),
    "acw_birney": portrait("David B. Birney - Brady-Handy.jpg", "David B. Birney", "Mathew Brady", "1855–1865", focus="50% 25%"),
    "acw_getty": portrait("Gettygw1m.jpg", "George W. Getty", "unknown photographer", focus="50% 25%"),
    "acw_humphreys": portrait("Andrew A. Humphreys - Brady-Handy.jpg", "Andrew A. Humphreys", "Mathew Brady", "1860–1875", focus="50% 25%"),
    "acw_griffin": portrait("CharlesGriffin.jpg", "Charles Griffin", "Mathew Brady", "1860–1870", focus="50% 25%"),
    "acw_early": portrait("Jubal Early.jpg", "Jubal A. Early", "unknown photographer", "1861–1865", focus="50% 25%"),
    "acw_taliaferro": portrait("William B. Taliaferro, circa 1865.jpg", "William B. Taliaferro", "unknown photographer", "c. 1865", focus="50% 25%"),
    "acw_ransom": portrait("Bust portrait of Major General Robert Ransom, Jr. in uniform.png", "Robert Ransom Jr", "unknown photographer", "1861–1865", focus="50% 25%"),
    "acw_ep_alexander": portrait("EdwardPAlexander.jpg", "E. Porter Alexander", "unknown photographer", focus="50% 25%"),
    "acw_rw_johnson": portrait("RichardWJohnson.jpg", "Richard W. Johnson", "unknown photographer", "1864", focus="50% 25%"),
    "acw_negley": portrait("James Scott Negley.jpg", "James S. Negley", "Mathew Brady", "1860–1875", focus="50% 25%"),
    "acw_jm_palmer": portrait("JohnMPalmer.png", "John M. Palmer", "unknown photographer", "1880–1900", focus="50% 25%"),
    "acw_van_cleve": portrait("HoratioPVanCleve.jpg", "Horatio P. Van Cleve", "unknown photographer", "1862–1865", focus="50% 25%"),
    "acw_st_clair_morton": portrait("James St. Clair Morton.jpg", "James St. Clair Morton", "unknown photographer", "1863", focus="50% 25%", small=True),
    "acw_mccown": portrait("JPMcCown.jpg", "John P. McCown", "unknown photographer", "1861–1865", focus="50% 25%"),
    "acw_cleburne": portrait("Maj. Gen. Patrick Cleburne.jpg", "Patrick R. Cleburne", "unknown photographer", focus="50% 25%"),
    "acw_rodes": portrait("Robert E. Rodes2.jpg", "Robert E. Rodes", "unknown photographer", focus="50% 25%"),
    "acw_colston": portrait("Raleigh Edward Colston, C.S.A.jpg", "Raleigh E. Colston", "unknown photographer", "1860–1870", focus="50% 25%"),
    "acw_devens": portrait("Hon. Charles Devens of Mass. Atty Gen. Hayes Cabinet.png", "Charles Devens", "unknown photographer", focus="50% 25%"),
    "acw_steinwehr": portrait("Adolph von Steinwehr.JPG", "Adolph von Steinwehr", "unknown photographer", focus="50% 25%"),
    "acw_schurz": portrait("Schurz, Hon. Carl of Missouri Crop.jpg", "Carl Schurz", "Mathew Brady", "1865–1880", focus="50% 25%"),
    "acw_berry": portrait("HGBerry.jpg", "Hiram G. Berry", "Mathew Brady", "1860–1865", focus="50% 25%"),
    "acw_whipple": portrait("Amiel Weeks Whipple.jpg", "Amiel W. Whipple", "unknown photographer", focus="50% 25%"),
    "acw_geary": portrait("Gen. J.W. Geary Crop.jpg", "John W. Geary", "Mathew Brady", "1855–1865", focus="50% 25%"),
    "acw_newton": portrait("John Newton by the Studio of Mathew Brady.jpg", "John Newton", "Mathew Brady", focus="50% 25%"),
    "acw_wth_brooks": portrait("WTHBrooks.jpg", "William T. H. Brooks", "unknown photographer", "1861–1865", focus="50% 25%", small=True),
    "acw_howe": portrait("Albion P. Howe - Brady-Handy.jpg", "Albion P. Howe", "Mathew Brady", "1860–1865", focus="50% 25%"),
    "acw_hovey": portrait("Gen Alvin P Hovey 06985r.jpg", "Alvin P. Hovey", "unknown photographer", focus="50% 25%"),
    "acw_logan": portrait("John Alexander Logan.jpg", "John A. Logan", "unknown photographer", focus="50% 25%"),
    "acw_crocker": portrait("Marcellus-M-Crocker.jpg", "Marcellus M. Crocker", "unknown photographer", focus="50% 25%"),
    "acw_osterhaus": portrait("Peter J Osterhaus.jpg", "Peter J. Osterhaus", "Mathew Brady", "1860–1865", focus="50% 25%"),
    "acw_aj_smith": portrait("AJSmith.jpg", "Andrew J. Smith", "unknown photographer", "1861–1865", focus="50% 25%", small=True),
    "acw_blair": portrait("General Francis Preston Blair.jpg", "Francis P. Blair Jr", "unknown photographer", "1862", focus="50% 25%"),
    "acw_cl_stevenson": portrait("CLStevenson.jpg", "Carter L. Stevenson", "unknown photographer", "1861–1865", focus="50% 25%", small=True),
    "acw_bowen": portrait("GenJohnBowen.jpg", "John S. Bowen", "unknown photographer", "1860–1870", focus="50% 25%", small=True),
    "acw_loring": portrait("Portrait of Brigadier General William Wing Loring.png", "William W. Loring", "unknown photographer", "1862", focus="50% 25%"),
    "acw_pemberton": portrait("John C. Pemberton (cropped).jpg", "John C. Pemberton", "unknown photographer", focus="50% 25%"),
    "acw_steele": portrait("Frederick Steele (cropped, retouched).jpg", "Frederick Steele", "unknown photographer", "1860–1870", focus="50% 25%"),
    "acw_tuttle": portrait("James M Tuttle.jpg", "James M. Tuttle", "unknown photographer", "1860–1870", focus="50% 25%"),
    "acw_quinby": portrait("Isaac Ferdinand Quinby.jpg", "Isaac F. Quinby", "unknown photographer", focus="50% 25%"),
    "acw_mcarthur": portrait("JMcArthur.jpg", "John McArthur", "unknown photographer", "1861–1865", focus="50% 25%", small=True),
    "acw_forney": portrait("John Horace Forney.jpg", "John H. Forney", "unknown photographer", "1861–1865", focus="50% 25%", small=True),
    "acw_ml_smith": portrait("Martin Luther Smith.jpg", "Martin L. Smith", "unknown photographer", focus="50% 25%"),
    "acw_dm_gregg": portrait("David McMurtrie Gregg.jpg", "David McM. Gregg", "unknown photographer", "1860–1865", focus="50% 25%"),
    "acw_duffie": portrait("Portrait of Brig. Gen. Alfred N. Duffie, officer of the Federal Army (cropped).jpg", "Alfred N. Duffié", "Mathew Brady", "c. 1860", focus="50% 25%"),
    "acw_seymour": portrait("TSeymour.jpg", "Truman Seymour", "unknown photographer", "1861–1865", focus="50% 25%", small=True),
    "acw_whf_lee": portrait("WHF Lee LOC.jpg", "W. H. F. Lee", "Mathew Brady", "1860–1875", focus="50% 25%"),
    "acw_gillmore": portrait("Quincy Adams Gillmore.jpg", "Quincy A. Gillmore", "Mathew Brady", "1860–1865", focus="50% 25%"),
    "acw_shaw": portrait("Robert Gould Shaw.jpg", "Robert Gould Shaw", "unknown photographer", focus="50% 25%"),
    "acw_imboden": portrait("John D. Imboden.jpg", "John D. Imboden", "Mathew Brady", "1860–1865", focus="50% 25%"),
    "acw_jb_gordon": portrait("Jbgordon.jpg", "John B. Gordon", "Mathew Brady", "1860–1865", focus="50% 25%"),
    "acw_ramseur": portrait("Dodson Ramseur.jpg", "Stephen D. Ramseur", "unknown photographer", "1861–1865", focus="50% 25%"),
    "acw_mccausland": portrait("JMcCausland.jpg", "John McCausland", "unknown photographer", "1861–1865", focus="50% 25%"),
    "acw_warren": portrait("Portrait of Maj. Gen. Gouverneur K. Warren, officer of the Federal Army LOC cwpb.05646 (cropped).jpg", "Gouverneur K. Warren", "unknown photographer", "1860–1865", focus="50% 25%"),
    "acw_custer": portrait("Custer Bvt MG Geo A 1865 LC-BH831-365-crop.jpg", "George A. Custer", "Mathew Brady", focus="50% 25%"),
    "acw_crook": portrait("George Crook - Brady-Handy.jpg", "George Crook", "Mathew Brady", "1870–1880", focus="50% 25%"),
    "acw_pickett": portrait("GeorgePickett.jpeg", "George E. Pickett", "unknown photographer", focus="50% 25%"),
    "acw_fitz_lee": portrait("Fitzhugh Lee 1885 (cropped).jpg", "Fitzhugh Lee", "unknown photographer", "1885", focus="50% 25%"),
    "acw_hg_wright": portrait("HGWright.jpg", "Horatio G. Wright", "unknown photographer", focus="50% 25%"),
    "acw_kershaw": portrait("Kershaw.jpg", "Joseph B. Kershaw", "unknown photographer", "1860–1865", focus="50% 25%"),
    "acw_gwc_lee": portrait("George Washington Custis Lee.jpg", "G. W. C. Lee", "unknown photographer", focus="50% 25%"),
    "acw_ord": portrait("Eord.jpg", "Edward O. C. Ord", "unknown photographer", focus="50% 25%"),
    "acw_devin": portrait("Thomas C. Devin (cropped).jpg", "Thomas C. Devin", "unknown photographer", "1860–1870", focus="50% 25%"),
    "acw_bushrod_johnson": portrait("BJohnson.jpg", "Bushrod R. Johnson", "unknown photographer", focus="50% 25%"),
    "acw_grimes": portrait("General Bryan Grimes, CSA.jpg", "Bryan Grimes", "unknown photographer", focus="50% 25%"),
    "acw_ce_evans": portrait("Clement A Evans, Confederate General.jpg", "Clement A. Evans", "unknown photographer", "1861–1865", focus="50% 25%", small=True),
    "acw_ja_walker": portrait("JAWalker.jpg", "James A. Walker", "unknown photographer", "1901", focus="50% 25%", small=True),
    "acw_wheaton": portrait("FrankWheaton.jpg", "Frank Wheaton", "unknown photographer", "1861–1865", focus="50% 25%"),
    "acw_mackenzie": portrait("RSMackenzie.jpg", "Ranald S. Mackenzie", "unknown photographer", focus="50% 25%", small=True),
    "acw_rosser": portrait("TLRosser.jpg", "Thomas L. Rosser", "unknown photographer", focus="50% 25%"),
    "acw_ayres": portrait("Romeyn B. Ayres - Brady-Handy.jpg", "Romeyn B. Ayres", "Mathew Brady", "1855–1865", focus="50% 25%"),
    "acw_sw_crawford": portrait("Samuel W. Crawford - Brady-Handy.jpg", "Samuel W. Crawford", "Mathew Brady", "1860–1865", focus="50% 25%"),
    "acw_de_trobriand": portrait("General Régis de Trobriand.jpg", "Régis de Trobriand", "unknown photographer", "1860–1870", focus="50% 25%"),
    "acw_rs_foster": portrait("Robert S Foster.jpg", "Robert S. Foster", "unknown photographer", "1860–1870", focus="50% 25%"),
    "acw_jw_turner": portrait("Gen. John W. Turner - NARA - 529217 (cropped).jpg", "John W. Turner", "Mathew Brady", "1860–1865", focus="50% 25%"),
    "acw_miles": portrait("Portrait of Maj. Gen. (as of Oct. 21, 1865) Nelson A. Miles, officer of the Federal Army LOC cwpb.06148.jpg", "Nelson A. Miles", "Mathew Brady", "1860–1865", focus="50% 25%"),
})

U, C = "Union", "Confederate"
COMMANDERS.update({
    "first-bull-run": {U: ("Brig-Gen Irvin McDowell", "acw_mcdowell"), C: ("Gen Joseph E. Johnston, with Brig-Gen Beauregard", "acw_je_johnston")},
    "wilsons-creek": {U: ("Brig-Gen Nathaniel Lyon", "acw_lyon"), C: ("Brig-Gen Ben McCulloch, with Maj-Gen Price", "acw_mcculloch")},
    "mill-springs": {U: ("Brig-Gen George H. Thomas", "acw_thomas"), C: ("Maj-Gen George B. Crittenden", "acw_gb_crittenden")},
    "fort-donelson": {U: ("Brig-Gen Ulysses S. Grant", "acw_grant"), C: ("Brig-Gen John B. Floyd", "acw_floyd")},
    "pea-ridge": {U: ("Brig-Gen Samuel R. Curtis", "acw_curtis"), C: ("Maj-Gen Earl Van Dorn", "acw_van_dorn")},
    "kernstown": {U: ("Brig-Gen James Shields", "acw_shields"), C: ("Maj-Gen Thomas J. Jackson", "acw_jackson")},
    "shiloh": {U: ("Maj-Gen Ulysses S. Grant, with Maj-Gen Buell", "acw_grant"), C: ("Gen Albert Sidney Johnston, then Gen Beauregard", "acw_as_johnston")},
    "first-winchester": {U: ("Maj-Gen Nathaniel P. Banks", "acw_banks"), C: ("Maj-Gen Thomas J. Jackson", "acw_jackson")},
    "seven-pines": {U: ("Maj-Gen George B. McClellan", "acw_mcclellan"), C: ("Gen Joseph E. Johnston", "acw_je_johnston")},
    "cross-keys-port-republic": {U: ("Maj-Gen John C. Frémont, and Brig-Gen Erastus B. Tyler", "acw_fremont"), C: ("Maj-Gen Thomas J. Jackson", "acw_jackson")},
    "gaines-mill": {U: ("Brig-Gen Fitz John Porter", "acw_porter"), C: ("Gen Robert E. Lee", "acw_lee")},
    "malvern-hill": {U: ("Brig-Gen Fitz John Porter, for McClellan", "acw_porter"), C: ("Gen Robert E. Lee", "acw_lee")},
    "cedar-mountain": {U: ("Maj-Gen Nathaniel P. Banks", "acw_banks"), C: ("Maj-Gen Thomas J. Jackson", "acw_jackson")},
    "second-manassas": {U: ("Maj-Gen John Pope", "acw_pope"), C: ("Gen Robert E. Lee", "acw_lee")},
    "antietam": {U: ("Maj-Gen George B. McClellan", "acw_mcclellan"), C: ("Gen Robert E. Lee", "acw_lee")},
    "corinth": {U: ("Maj-Gen William S. Rosecrans", "acw_rosecrans"), C: ("Maj-Gen Earl Van Dorn, with Maj-Gen Price", "acw_van_dorn")},
    "perryville": {U: ("Maj-Gen Don Carlos Buell", "acw_buell"), C: ("Gen Braxton Bragg", "acw_bragg")},
    "fredericksburg": {U: ("Maj-Gen Ambrose E. Burnside", "acw_burnside"), C: ("Gen Robert E. Lee", "acw_lee")},
    "stones-river": {U: ("Maj-Gen William S. Rosecrans", "acw_rosecrans"), C: ("Gen Braxton Bragg", "acw_bragg")},
    "chancellorsville": {U: ("Maj-Gen Joseph Hooker", "acw_hooker"), C: ("Gen Robert E. Lee", "acw_lee")},
    "champion-hill": {U: ("Maj-Gen Ulysses S. Grant", "acw_grant"), C: ("Lt-Gen John C. Pemberton", "acw_pemberton")},
    "vicksburg": {U: ("Maj-Gen Ulysses S. Grant", "acw_grant"), C: ("Lt-Gen John C. Pemberton", "acw_pemberton")},
    "brandy-station": {U: ("Brig-Gen Alfred Pleasonton", "acw_pleasonton"), C: ("Maj-Gen J. E. B. Stuart", "acw_stuart")},
    "fort-wagner": {U: ("Brig-Gen Quincy A. Gillmore, with Brig-Gen Seymour", "acw_gillmore"), C: ("Brig-Gen William B. Taliaferro", "acw_taliaferro")},
    "new-market": {U: ("Maj-Gen Franz Sigel", "acw_sigel"), C: ("Maj-Gen John C. Breckinridge", "acw_breckinridge")},
    "monocacy": {U: ("Maj-Gen Lew Wallace", "acw_lew_wallace"), C: ("Lt-Gen Jubal A. Early", "acw_early")},
    "five-forks": {U: ("Maj-Gen Philip H. Sheridan", "acw_sheridan"), C: ("Maj-Gen George E. Pickett", "acw_pickett")},
    "sailors-creek": {U: ("Maj-Gen Philip H. Sheridan, with Maj-Gen Wright and Maj-Gen Humphreys", "acw_sheridan"), C: ("Lt-Gen Richard S. Ewell, with Lt-Gen Anderson and Maj-Gen Gordon", "acw_ewell")},
    "appomattox": {U: ("Lt-Gen Ulysses S. Grant", "acw_grant"), C: ("Gen Robert E. Lee", "acw_lee")},
})

# Each force's commander, by the portrait's key without its "acw_"
for _battle, _forces in {
    "first-bull-run": {"tyler": "tyler", "hunter": "hunter", "heintzelman": "heintzelman", "miles": "miles",
                       "shenandoah": "je_johnston", "left": "beauregard"},
    "wilsons-creek": {"lyon": "lyon", "sigel": "sigel", "mcculloch": "mcculloch", "price": "price"},
    "mill-springs": {"thomas": "thomas", "crittenden": "gb_crittenden"},
    "fort-donelson": {"mcclernand": "mcclernand", "smith": "cf_smith", "lew-wallace": "lew_wallace", "buckner": "buckner",
                      "pillow": "pillow", "floyd": "floyd"},
    "pea-ridge": {"sigel": "sigel", "davis": "jc_davis", "carr": "carr", "mcculloch": "mcculloch", "pike": "pike", "price": "price"},
    "kernstown": {"shields": "kimball", "jackson": "jackson"},
    "shiloh": {"mcclernand": "mcclernand", "wallace": "whl_wallace", "lew-wallace": "lew_wallace", "hurlbut": "hurlbut",
               "sherman": "sherman", "prentiss": "prentiss", "mccook": "amd_mccook", "nelson": "nelson",
               "crittenden": "tl_crittenden", "wood": "tj_wood", "clark": "clark", "cheatham": "cheatham", "ruggles": "ruggles",
               "withers": "withers", "hardee": "hardee", "breckinridge": "breckinridge", "cavalry": "forrest"},
    "first-winchester": {"banks": "banks", "jackson": "jackson", "ewell": "ewell"},
    "seven-pines": {"casey": "casey", "couch": "couch", "kearny": "kearny", "hooker": "hooker", "sedgwick": "sedgwick",
                    "richardson": "richardson", "longstreet": "longstreet", "dh-hill": "dh_hill", "huger": "huger", "whiting": "whiting"},
    "cross-keys-port-republic": {"blenker": "blenker", "fremont": "fremont", "tyler": "eb_tyler", "ewell": "ewell", "jackson": "jackson"},
    "gaines-mill": {"morell": "morell", "sykes": "sykes", "mccall": "mccall", "slocum": "slocum", "sumner": "french", "cooke": "cooke",
                    "ap-hill": "ap_hill", "longstreet": "longstreet", "jackson": "jackson", "ewell": "ewell", "whiting": "whiting",
                    "dh-hill": "dh_hill"},
    "malvern-hill": {"morell": "morell", "sykes": "sykes", "couch": "couch", "richardson": "richardson", "hunt": "hunt",
                     "dh-hill": "dh_hill", "magruder": "magruder", "huger": "huger"},
    "cedar-mountain": {"williams": "williams", "augur": "augur", "ricketts": "ricketts", "winder": "winder", "ewell": "ewell",
                       "ap-hill": "ap_hill"},
    "second-manassas": {"sigel": "sigel", "king": "king", "ricketts": "ricketts", "reynolds": "reynolds", "kearny": "kearny",
                        "hooker": "hooker", "morell": "butterfield", "sykes": "sykes", "reno": "reno", "cavalry": "buford",
                        "jackson": "jackson", "ap-hill": "ap_hill", "ewell": "ewell", "hood": "hood", "kemper": "kemper",
                        "dr-jones": "dr_jones", "wilcox": "wilcox", "rh-anderson": "rh_anderson", "artillery": "sd_lee", "stuart": "stuart"},
    "antietam": {"doubleday": "doubleday", "ricketts": "ricketts", "meade": "meade", "richardson": "richardson", "sedgwick": "sedgwick",
                 "french": "french", "sykes": "sykes", "smith": "wf_smith", "willcox": "willcox", "sturgis": "sturgis", "rodman": "rodman",
                 "kanawha": "scammon", "williams": "williams", "greene": "gs_greene", "pleasonton": "pleasonton",
                 "mclaws": "mclaws", "rh-anderson": "rh_anderson", "dr-jones": "dr_jones", "walker": "jg_walker", "hood": "hood",
                 "artillery": "sd_lee", "lawton": "lawton", "ap-hill": "ap_hill", "jackson": "jackson", "dh-hill": "dh_hill", "stuart": "stuart"},
    "corinth": {"stanley": "stanley", "hamilton": "cs_hamilton", "davies": "ta_davies", "mckean": "mckean", "mizner": "mizner",
                "hebert": "hebert", "maury": "maury", "lovell": "lovell"},
    "perryville": {"rousseau": "rousseau", "jackson": "js_jackson", "sheridan": "sheridan", "mitchell": "rb_mitchell",
                   "schoepf": "schoepf", "cheatham": "cheatham", "anderson": "patton_anderson", "buckner": "buckner",
                   "wheeler": "wheeler"},
    "fredericksburg": {"meade": "meade", "gibbon": "gibbon", "doubleday": "doubleday", "birney": "birney", "french": "french",
                       "hancock": "hancock", "howard": "oo_howard", "sturgis": "sturgis", "getty": "getty", "griffin": "griffin",
                       "humphreys": "humphreys", "sykes": "sykes", "ap-hill": "ap_hill", "early": "early", "taliaferro": "taliaferro",
                       "dh-hill": "dh_hill", "mclaws": "mclaws", "ransom": "ransom", "rh-anderson": "rh_anderson", "hood": "hood",
                       "artillery": "ep_alexander", "stuart": "stuart"},
    "stones-river": {"davis": "jc_davis", "johnson": "rw_johnson", "sheridan": "sheridan", "rousseau": "rousseau", "negley": "negley",
                     "wood": "tj_wood", "palmer": "jm_palmer", "van-cleve": "van_cleve", "stanley": "stanley",
                     "pioneers": "st_clair_morton", "cheatham": "cheatham", "withers": "withers", "breckinridge": "breckinridge",
                     "cleburne": "cleburne", "mccown": "mccown", "wheeler": "wheeler"},
    "chancellorsville": {"devens": "devens", "steinwehr": "steinwehr", "schurz": "schurz", "birney": "birney", "berry": "berry",
                         "whipple": "whipple", "williams": "williams", "geary": "geary", "hancock": "hancock", "sykes": "sykes",
                         "newton": "newton", "howe": "howe", "brooks": "wth_brooks", "rodes": "rodes", "colston": "colston",
                         "ap-hill": "ap_hill", "mclaws": "mclaws", "rh-anderson": "rh_anderson", "early": "early",
                         "artillery": "ep_alexander", "stuart": "stuart"},
    "champion-hill": {"hovey": "hovey", "logan": "logan", "crocker": "crocker", "osterhaus": "osterhaus", "carr": "carr",
                      "smith": "aj_smith", "blair": "blair", "stevenson": "cl_stevenson", "bowen": "bowen", "loring": "loring"},
    "vicksburg": {"blair": "blair", "steele": "steele", "tuttle": "tuttle", "logan": "logan", "quinby": "quinby",
                  "mcarthur": "mcarthur", "osterhaus": "osterhaus", "smith": "aj_smith", "carr": "carr", "hovey": "hovey",
                  "stevenson": "cl_stevenson", "forney": "forney", "bowen": "bowen", "ml-smith": "ml_smith"},
    "brandy-station": {"buford": "buford", "gregg": "dm_gregg", "duffie": "duffie", "stuart": "stuart", "lee": "whf_lee"},
    "fort-wagner": {"seymour": "seymour", "taliaferro": "taliaferro"},
    "new-market": {"sigel": "sigel", "breckinridge": "breckinridge"},
    "monocacy": {"ricketts": "ricketts", "wallace": "lew_wallace", "gordon": "jb_gordon", "ramseur": "ramseur", "mccausland": "mccausland"},
    "five-forks": {"devin": "devin", "custer": "custer", "ayres": "ayres", "griffin": "griffin", "crawford": "sw_crawford",
                   "pickett": "pickett", "fitz-lee": "fitz_lee", "whf-lee": "whf_lee"},
    "sailors-creek": {"wheaton": "wheaton", "seymour": "seymour", "custer": "custer", "crook": "crook", "devin": "devin",
                      "miles": "miles", "de-trobriand": "de_trobriand", "kershaw": "kershaw", "gwc-lee": "gwc_lee",
                      "pickett": "pickett", "johnson": "bushrod_johnson", "grimes": "grimes", "walker": "ja_walker"},
    "appomattox": {"crook": "crook", "custer": "custer", "devin": "devin", "foster": "rs_foster", "turner": "jw_turner",
                   "griffin": "griffin", "ayres": "ayres", "crawford": "sw_crawford", "grimes": "grimes", "walker": "ja_walker",
                   "evans": "ce_evans", "fitz-lee": "fitz_lee"},
}.items():
    for _force, _key in _forces.items():
        FORCE_PORTRAITS[f"{_battle}-{_force}"] = f"acw_{_key}"

CAMPAIGN_COMMANDERS["american-civil-war"] = [("Grant", "acw_grant"), ("Lee", "acw_lee"), ("Sherman", "acw_sherman"), ("Jackson", "acw_jackson")]

NAMED_COMMANDERS.update({
    "ue-cmd-mcclellan": "acw_mcclellan", "ue-cmd-grant": "acw_grant", "uw-cmd-grant": "acw_grant", "uw-cmd-sherman": "acw_sherman",
    "ce-cmd-lee": "acw_lee", "ce-cmd-jackson": "acw_jackson", "ce-cmd-longstreet": "acw_longstreet", "ce-cmd-hood": "acw_hood",
    "cw-cmd-hood": "acw_hood", "cw-cmd-bragg": "acw_bragg",
})


# The Campaign in Egypt and Syria (Blood in the Sands): Bonaparte as he was then, the Army of the Orient's generals
# (Lanusse drawn in Egypt by André Dutertre), Murad Bey from the Description de l'Égypte, and the British of 1801
PORTRAITS.update({
    "bonaparte": portrait("Antoine-Jean Gros - Bonaparte au pont d'Arcole.jpg", "Napoleon Bonaparte at the Bridge of Arcole", "Antoine-Jean Gros", "1796", "50% 14%"),
    "desaix": portrait("Andrea Appiani - General Desaix - WGA00782.jpg", "Louis Desaix", "Andrea Appiani", "1800", "50% 16%"),
    "kleber": portrait("Louis Léopold Boilly - Portrait du général Jean-Baptiste Kléber (1753-1800) - P720 - Musée Carnavalet.jpg", "Jean-Baptiste Kléber", "Louis-Léopold Boilly", "1800", "50% 16%"),
    "dumas": portrait("Thomas Alexandre Dumas - Olivier Pichat.jpg", "Thomas-Alexandre Dumas", "Olivier Pichat", None, "50% 16%"),
    "menou": portrait("Jacques-François Menou General.jpg", "Jacques-François Menou", "unknown artist", None, "50% 18%"),
    "bon": portrait("Louis André Bon.jpg", "Louis André Bon", "unknown artist", None, "50% 18%", small=True),
    "lannes": portrait("Lannes par Gerard.jpg", "Jean Lannes", "François Gérard", "1810", "50% 16%", small=True),
    "lanusse": portrait("Portrait du général Lanusse, G.20828-62.jpg", "François Lanusse", "André Dutertre", "1798–1801", "50% 18%"),
    "rampon": portrait("Antoine-Guillaume Rampon.jpg", "Antoine-Guillaume Rampon", "after Ambroise Tardieu", None, "50% 18%"),
    "leclerc": portrait("Général CHARLES-EMMANUEL LECLERC (1772-1802).jpg", "Charles Leclerc", "François Kinson", "1804", "50% 14%"),
    "murad": portrait("Murad Bey by Dutertre in Description de l Egypte 1809.jpg", "Murad Bey", "André Dutertre", "1809", "50% 18%"),
    "mehmet_ali": portrait("ModernEgypt, Muhammad Ali by Auguste Couder, BAP 17996.jpg", "Muhammad Ali Pasha", "Auguste Couder", "1841", "50% 14%"),
    "abercromby": portrait("Sir Ralph Abercromby by John Hoppner.jpg", "Sir Ralph Abercromby", "after John Hoppner", "c. 1798", "50% 18%"),
    "hutchinson": portrait("General Sir John Hely-Hutchinson, 2nd Earl of Donoughmore, 1827.webp", "Sir John Hely-Hutchinson", "William Robinson", "1827", "50% 18%"),
    "stuart_maida": portrait("Portrait of Major General Sir John Stuart K.B. & K.C (4673031) (cropped).jpg", "Sir John Stuart", "Anthony Cardon", None, "50% 18%"),
})
FORCE_PORTRAITS.update({
    "pyramids-desaix": "desaix", "pyramids-reynier": "reynier", "pyramids-kleber": "kleber", "pyramids-menou": "menou",
    "pyramids-bon": "bon", "pyramids-dumas": "dumas", "pyramids-murad": "murad",
    "mount-tabor-kleber": "kleber", "mount-tabor-bonaparte": "bonaparte",
    "abukir-1799-infantry": "bonaparte", "abukir-1799-murat": "murat",
    "canopus-friant": "friant", "canopus-menou": "menou", "canopus-moore": "abercromby", "canopus-hutchinson": "hutchinson",
})
# Sides with no portrait known (the Ottoman commanders) are named without one
COMMANDERS.update({
    "pyramids": {"French": ("Napoleon Bonaparte", "bonaparte"), "Mameluke": ("Murad Bey", "murad")},
    "mount-tabor": {"French": ("Napoleon Bonaparte", "bonaparte"), "Ottoman": ("Abdullah Pasha al-Azm", None)},
    "abukir-1799": {"French": ("Napoleon Bonaparte", "bonaparte"), "Ottoman": ("Mustafa Pasha", None)},
    "canopus": {"French": ("Jacques-François Menou", "menou"), "British": ("Sir Ralph Abercromby", "abercromby")},
})
CAMPAIGN_COMMANDERS["egypt-1798"] = [("Bonaparte", "bonaparte"), ("Kléber", "kleber"), ("Murad Bey", "murad"), ("Abercromby", "abercromby")]
NAMED_COMMANDERS.update({
    "bsf-cmd-napoleon": "bonaparte", "bsf-cmd-kleber": "kleber", "bsf-cmd-desaix": "desaix", "bsf-cmd-dumas": "dumas",
    "bsm-cmd-murad": "murad", "bso-cmd-mehmet-ali": "mehmet_ali", "bsb-cmd-abercromby": "abercromby", "bsb-cmd-moore": "moore",
})

# Brigade generals in the historical forces with portraits but no force of their own to show them on: the builder and
# the roster sheet find them by name for the brigades they lead (Leclerc's brigade at the Pyramids). Written to
# src/data/general-portraits.json by running this file.
# Each with the army lists he led brigades of, so he isn't taken for another general of his name (Stuart for J.E.B.)
BRIGADE_GENERALS = {
    "lannes": ["army-of-the-orient"],
    "lanusse": ["army-of-the-orient"],
    "rampon": ["army-of-the-orient"],
    "leclerc": ["army-of-the-orient"],
    "stuart_maida": ["abercromby-expedition"],
}


# The Thirty Years War (The Devil's Playground): the dramatis personae, offered as commanders' ratings in the Pike &
# Shotte lists. Each is titled as the lists name him, as that's how the builder finds him, for the armies he can lead.
DP_HRE_1618, DP_LEAGUE, DP_PALATINATE, DP_GERMAN = "holy-roman-empire-1618", "catholic-league", "palatinate-bohemia", "protestant-german-state"
DP_SPAIN, DP_DUTCH, DP_DENMARK, DP_HRE_1625 = "spanish-1618", "united-provinces", "danish", "holy-roman-empire-1625"
DP_ENGLAND, DP_SWEDEN_1618, DP_SAXONY, DP_FRANCE = "english", "swedish-1618", "saxon", "french-1635"
DP_HRE_1635, DP_SWEDEN_1635 = "holy-roman-empire-1635", "swedish-1635"
PORTRAITS.update({
    "dp_bucquoy": portrait("Charles Bonaventura de Longueval, Count de Bucquoi, by Pieter Paul Rubens.jpg", "Count of Bucquoy", "Peter Paul Rubens", "1621", "50% 18%"),
    "dp_tilly": portrait("Johann Tserclaes count of Tilly.jpg", "Count von Tilly", "unknown artist", None, "50% 18%"),
    "dp_pappenheim": portrait("Gottfried Henrich von Pappenheim-Treuchtlingen, 1594-1632 - Nationalmuseum - 15460.tif", "Count Pappenheim", "unknown artist", None, "50% 18%"),
    "dp_anhalt": portrait("Christian I. von Anhalt-Bernburg, 1609.jpg", "Christian I of Anhalt", "circle of Michiel van Mierevelt", "1609", "50% 18%"),
    "dp_thurn": portrait("Arolsen Klebeband 01 363.jpg", "Heinrich von Thurn", "Willem Jacobsz Delff", "1625", "50% 22%"),
    "dp_brunswick": portrait("Herzog Christian von Braunschweig-Lüneburg.jpg", "Christian of Brunswick", "Anthonie van Ravesteyn", "1620", "50% 16%"),
    "dp_mansfeld": portrait("PeterErnstIIofMansfield02.jpg", "Ernst von Mansfeld", "unknown artist", None, "50% 18%"),
    "dp_spinola": portrait("Peter Paul Rubens - Portrait of Ambrogio Spinola - WGA20376.jpg", "Ambrogio Spinola", "Peter Paul Rubens", "c. 1625", "50% 18%"),
    "dp_cardinal_infante": portrait("Fernando de Austria (cropped).jpg", "Cardinal Infante Ferdinand", "Gaspar de Crayer", "1639", "50% 16%"),
    "dp_frederick_henry": portrait("FrederickHenryPrinceOfOrange.jpg", "Frederick Henry, Prince of Orange", "Anthony van Dyck", "c. 1629", "50% 16%"),
    "dp_christian_iv": portrait("Christian IV Pieter Isaacsz 1612.jpg", "Christian IV, King of Denmark", "Pieter Isaacsz", "c. 1612", "50% 16%"),
    "dp_bernard": portrait("Portret van Bernhard, hertog van Saksen-Weimar Theatrum pontificum, imperatorum, regum, ducum (serietitel), RP-P-1911-5117.jpg", "Bernard of Saxe-Weimar", "unknown engraver", None, "50% 30%"),
    "dp_wallenstein": portrait("Albrecht von Wallenstein.jpeg", "Albrecht von Wallenstein", "Julius Schnorr von Carolsfeld", None, "50% 18%"),
    "dp_gallas": portrait("Matthias von Gallas, 1584-1647 - Nationalmuseum - 15463.tif", "Matthias Gallas", "unknown artist", None, "50% 18%"),
    "dp_vere": portrait("Michiel Jansz. van Miereveld (1567-1641) - Sir Horatio de Vere (1565–1635), Baron Vere of Tilbury - 493060 - National Trust.jpg", "Horace Vere", "Michiel van Mierevelt", "1629", "50% 18%"),
    "dp_gustav": portrait("Attributed to Jacob Hoefnagel - Gustavus Adolphus, King of Sweden 1611-1632 - Google Art Project.jpg", "King Gustav II Adolf", "attributed to Jacob Hoefnagel", "1624", "50% 16%"),
    "dp_torstensson": portrait("Lennart Torstenson, 1603-51 - Nationalmuseum - 40308.tif", "Lennart Torstensson", "unknown artist", "1648", "50% 18%"),
    "dp_horn": portrait("Gustav Horn af Björneborg, 1592-1657 (David Beck) - Nationalmuseum - 15324.tif", "Count Gustav Horn", "attributed to David Beck", None, "50% 18%"),
    "dp_johann_georg": portrait("Johann Georg I Saxony.jpg", "Johann Georg I, Elector of Saxony", "Frans Luycx", "1652", "50% 16%"),
    "dp_turenne": portrait("Henri de la Tour d'Auvergne, Vicomte de Turenne by Circle of Philippe de Champaigne.jpg", "Vicomte de Turenne", "circle of Philippe de Champaigne", None, "50% 18%"),
    "dp_conde": portrait("Louis, Grand Condé.PNG", "Louis de Bourbon, Prince of Condé", "Justus van Egmont", "c. 1654", "50% 18%"),
    "dp_richelieu": portrait("Champaigne portrait richelieu eb.jpg", "Cardinal Richelieu", "Philippe de Champaigne", "1642", "50% 14%"),
    "dp_mercy": portrait("Franz von Mercy.jpg", "Franz von Mercy", "unknown artist", None, "50% 18%", small=True),
})
BRIGADE_GENERALS.update({
    "dp_bucquoy": [DP_HRE_1618],
    "dp_tilly": [DP_LEAGUE],
    "dp_pappenheim": [DP_LEAGUE, DP_HRE_1625],
    "dp_anhalt": [DP_PALATINATE],
    "dp_thurn": [DP_PALATINATE, DP_SWEDEN_1618],
    "dp_brunswick": [DP_GERMAN],
    "dp_mansfeld": [DP_GERMAN],
    "dp_spinola": [DP_SPAIN],
    "dp_cardinal_infante": [DP_SPAIN],
    "dp_frederick_henry": [DP_DUTCH],
    "dp_christian_iv": [DP_DENMARK],
    "dp_bernard": [DP_DENMARK, DP_SWEDEN_1618, DP_FRANCE, DP_SWEDEN_1635],
    "dp_wallenstein": [DP_HRE_1625],
    "dp_gallas": [DP_HRE_1625, DP_HRE_1635],
    "dp_vere": [DP_ENGLAND],
    "dp_gustav": [DP_SWEDEN_1618],
    "dp_torstensson": [DP_SWEDEN_1618, DP_SWEDEN_1635],
    "dp_horn": [DP_SWEDEN_1618, DP_SWEDEN_1635],
    "dp_johann_georg": [DP_SAXONY],
    "dp_turenne": [DP_FRANCE],
    "dp_conde": [DP_FRANCE],
    "dp_richelieu": [DP_FRANCE],
    "dp_mercy": [DP_HRE_1635],
})


# The British Civil Wars (To Kill a King): the dramatis personae, titled as the lists name them, for the armies they lead
TK_COV_1639, TK_COV, TK_EARLY_ROY, TK_EARLY_OX, TK_LATE_OX = "scots-covenanter-1639", "scots-covenanter", "early-royalist", "early-oxford", "late-oxford"
TK_CORNISH, TK_WESTERN, TK_NORTHERN, TK_MARCHES = "cornish-1643", "western-1644", "northern-royalist", "welsh-marches"
TK_ESSEX, TK_WALLER, TK_FAIRFAX, TK_EASTERN, TK_NEW_MODEL = "essex", "waller", "fairfax-northern", "eastern-association", "new-model-army"
TK_MONTROSE = ["montrose-1644", "montrose-1645", "montrose-traditional"]
PORTRAITS.update({
    "tk_leven": portrait("Alexleslie.jpg", "Lord Leven", "unknown artist", None, "50% 18%"),
    "tk_charles": portrait("King Charles I after original by van Dyck.jpg", "King Charles I", "workshop of Anthony van Dyck", "1636", "50% 12%"),
    "tk_rupert": portrait("Peter Lely - Prince Rupert of the Rhine - Google Art Project.jpg", "Prince Rupert", "Peter Lely", "c. 1670", "50% 16%"),
    "tk_astley": portrait("Jacob Astley, 1st Baron Astley of Reading.jpg", "Lord Jacob Astley", "English school", "mid-17th century", "50% 18%"),
    "tk_hopton": portrait("Ralph Hopton, 1st Baron Hopton of Stratton from NPG.jpg", "Lord Hopton", "unknown artist", "c. 1637", "50% 18%"),
    "tk_grenville": portrait("BevilGrenvilleAfterVanDyckV&A.PNG", "Sir Bevil Grenville", "after Anthony van Dyck", None, "50% 18%"),
    "tk_lisle": portrait("Sir George Lisle.jpg", "George Lisle", "Michiel van der Gucht", "1713", "50% 22%"),
    "tk_byron": portrait("John1stLordByron.jpg", "Lord Byron", "William Dobson", "c. 1643", "50% 16%"),
    "tk_essex": portrait("Mw02134.jpg", "The Earl of Essex", "unknown artist", "c. 1620", "50% 14%"),
    "tk_skippon": portrait("Philipskippon (cropped).jpg", "Philip Skippon", "unknown artist", None, "50% 18%"),
    "tk_waller": portrait("Sir William Waller by Cornelius Johnson.jpg", "Sir William Waller", "Cornelis Janssens van Ceulen", None, "50% 18%"),
    "tk_haselrig": portrait("SirArthurHaselrig.jpg", "Sir Arthur Haselrig", "unknown artist", "1640", "50% 18%"),
    "tk_fairfax": portrait("General Thomas Fairfax (1612-1671) by Robert Walker and studio.jpg", "Sir Thomas Fairfax", "workshop of Robert Walker", None, "50% 14%"),
    "tk_cromwell": portrait("Oliver Cromwell by Samuel Cooper.jpg", "Oliver Cromwell", "after Samuel Cooper", "1656", "50% 20%"),
    "tk_montrose": portrait("1st Marquess of Montrose.jpg", "James Graham, Marquis of Montrose", "workshop of Anthony van Dyck", "1636", "50% 18%"),
    "tk_oneill": portrait("Owen Roe O'Neill.JPG", "Owen Roe O'Neill", "unknown artist", None, "50% 18%"),
})
BRIGADE_GENERALS.update({
    "tk_leven": [TK_COV_1639, TK_COV],
    "tk_charles": [TK_EARLY_ROY, TK_EARLY_OX, TK_LATE_OX],
    "tk_rupert": [TK_EARLY_ROY, TK_EARLY_OX, TK_LATE_OX, TK_NORTHERN, TK_MARCHES],
    "tk_astley": [TK_EARLY_OX, TK_LATE_OX],
    "tk_hopton": [TK_CORNISH],
    "tk_grenville": [TK_CORNISH],
    "tk_lisle": [TK_WESTERN],
    "tk_byron": [TK_MARCHES],
    "tk_essex": [TK_ESSEX],
    "tk_skippon": [TK_ESSEX, TK_NEW_MODEL],
    "tk_waller": [TK_WALLER],
    "tk_haselrig": [TK_WALLER],
    "tk_fairfax": [TK_FAIRFAX, TK_NEW_MODEL],
    "tk_cromwell": [TK_EASTERN, TK_NEW_MODEL],
    "tk_montrose": TK_MONTROSE,
    "tk_oneill": ["irish-confederate"],
})


# The Sengoku Jidai (Wars of the Samurai): the dramatis personae, for the clan armies they may lead
PORTRAITS.update({
    "ws_nobunaga": portrait("Odanobunaga.jpg", "Oda Nobunaga", "after Kanō Sōshū", "1583", "50% 30%"),
    "ws_hideyoshi": portrait("Toyotomi hideyoshi.jpg", "Toyotomi Hideyoshi", "Kanō Mitsunobu", "c. 1601", "50% 25%"),
    "ws_ieyasu": portrait("Tokugawa Ieyasu2.JPG", "Tokugawa Ieyasu", "Kanō Tan'yū", "early Edo period", "50% 22%"),
})
BRIGADE_GENERALS.update({
    "ws_nobunaga": ["samurai-clan", "oda"],
    "ws_hideyoshi": ["samurai-clan", "oda", "toyotomi"],
    "ws_ieyasu": ["samurai-clan", "matsudaira", "tokugawa"],
})


def write_generals():
    import json
    import sys
    from pathlib import Path
    out = [{"nations": nations, "portrait": PORTRAITS[key]} for key, nations in BRIGADE_GENERALS.items()]
    # The American War of Independence's, kept with its other portraits (scripts/lists/awi_portraits.py)
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lists"))
    import awi_portraits
    out += [{"nations": nations, "portrait": awi_portraits.PORTRAITS[key]} for key, nations in awi_portraits.AWI_GENERALS.items()]
    # The Anglo-Zulu War's (scripts/lists/zulu_portraits.py)
    import zulu_portraits
    out += [{"nations": nations, "portrait": zulu_portraits.PORTRAITS[key]} for key, nations in zulu_portraits.ZULU_GENERALS.items()]
    path = Path(__file__).resolve().parents[2] / "src" / "data" / "general-portraits.json"
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n")
    print(f"{len(out)} brigade generals' portraits")


if __name__ == "__main__":
    write_named()
    write_campaigns()
    write_generals()
