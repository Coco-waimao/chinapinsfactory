#!/usr/bin/env python3
"""Build localized German (/de/) and Spanish (/es/) landing pages and sync
bidirectional hreflang + header language switchers across the static site.

Usage:
    python scripts/i18n_build.py
"""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://www.chinapinsfactory.com"
TODAY = "2026-12-26"

# 6 core commercial pages translated into DE and ES
PAIRED_REL_PATHS = [
    "index.html",
    "products/custom-enamel-pins.html",
    "products/custom-metal-badges.html",
    "products/custom-metal-swag.html",
    "company/factory.html",
    "products/request-a-quote.html",
]


def canonical_path(rel_path: str) -> str:
    if rel_path == "index.html":
        return "/"
    return "/" + rel_path


def lang_url(lang: str, rel_path: str) -> str:
    cp = canonical_path(rel_path)
    if lang == "en":
        return BASE + cp
    return f"{BASE}/{lang}{cp}"


def lang_href(lang: str, rel_path: str) -> str:
    cp = canonical_path(rel_path)
    if lang == "en":
        return cp
    return f"/{lang}{cp}"


def render_lang_switch(current_lang: str, rel_path: str, is_paired: bool) -> str:
    links = []
    for code, label in [("en", "EN"), ("de", "DE"), ("es", "ES")]:
        href = lang_href(code, rel_path) if is_paired else ("/" if code == "en" else f"/{code}/")
        cur = ' aria-current="true"' if code == current_lang else ""
        links.append(f'<a href="{href}" hreflang="{code}"{cur}>{label}</a>')
    return '<div class="lang-switch" aria-label="Language">' + "".join(links) + "</div>"


def render_hreflang_tags(rel_path: str) -> str:
    en_u = lang_url("en", rel_path)
    de_u = lang_url("de", rel_path)
    es_u = lang_url("es", rel_path)
    return (
        f'  <link rel="alternate" hreflang="en" href="{en_u}">\n'
        f'  <link rel="alternate" hreflang="de" href="{de_u}">\n'
        f'  <link rel="alternate" hreflang="es" href="{es_u}">\n'
        f'  <link rel="alternate" hreflang="x-default" href="{en_u}">'
    )


# ------------------------------------------------------------------
# Localized UI chrome & full page content for DE and ES
# ------------------------------------------------------------------
CHROME = {
    "de": {
        "locale": "de_DE",
        "skip": "Zum Hauptinhalt springen",
        "announce_badge": "Nur B2B-Großhandel",
        "announce_items": ["12h kostenloser CAD-Entwurf", "Keine Mindestmenge", "Direkt ab Fabrik", "DDP weltweit"],
        "brand_sub": "Pin-Hersteller · Großhandel",
        "nav_products": "Produkte",
        "nav_enamel": "Emaille-Pins",
        "nav_badges": "Metall- & Magnetabzeichen",
        "nav_swag": "Challenge Coins & Medaillen",
        "nav_factory": "Unsere Fabrik",
        "nav_blog": "Blog (EN)",
        "nav_cta": "Angebot anfordern",
        "home_label": "Startseite",
        "footer_about": "Direkthersteller für individuelle Anstecknadeln, Emaille-Pins, Metallabzeichen und Challenge Coins in Kunshan, China. Eigene Stanz-, Druckguss-, Galvanik- und Emaille-Linien seit 2009. Ausschließlich B2B-Großhandel.",
        "footer_products": "Produkte",
        "footer_company": "Unternehmen",
        "footer_guides": "Ratgeber (EN)",
        "footer_copy": "&copy; 2026 China Pins Factory Co., Ltd. Alle Rechte vorbehalten. Kunshan, Jiangsu, China.",
        "mobile_quote": "Angebot anfordern",
        "rfq_subject": "B2B-Anfrage [DE] über chinapinsfactory.com",
    },
    "es": {
        "locale": "es_ES",
        "skip": "Ir al contenido principal",
        "announce_badge": "Solo mayoreo B2B",
        "announce_items": ["Prueba CAD gratis en 12h", "Sin pedido mínimo", "Fábrica directa", "Envío DDP global"],
        "brand_sub": "Fábrica de pines al por mayor",
        "nav_products": "Productos",
        "nav_enamel": "Pines esmaltados",
        "nav_badges": "Insignias metálicas y con imán",
        "nav_swag": "Monedas y medallas",
        "nav_factory": "Nuestra fábrica",
        "nav_blog": "Blog (EN)",
        "nav_cta": "Solicitar cotización",
        "home_label": "Inicio",
        "footer_about": "Fabricante directo de pines personalizados, insignias metálicas, monedas conmemorativas y medallas en Kunshan, China. Estampado, fundición, galvanoplastia, esmaltado y control de calidad propios desde 2009. Solo producción mayorista B2B.",
        "footer_products": "Productos",
        "footer_company": "Empresa",
        "footer_guides": "Guías (EN)",
        "footer_copy": "&copy; 2026 China Pins Factory Co., Ltd. Todos los derechos reservados. Kunshan, Jiangsu, China.",
        "mobile_quote": "Pedir cotización",
        "rfq_subject": "Solicitud B2B [ES] desde chinapinsfactory.com",
    },
}


PAGES = {
    "de": {
        "index.html": {
            "title": "Individuelle Anstecknadeln & Pins | Fabrik China",
            "desc": "Anstecknadeln & Emaille-Pins direkt ab Fabrik in Kunshan, China. Hart- & Weichemaille, 3D-Druckguss, keine Mindestmenge, 12h CAD-Entwurf, DDP-Versand.",
            "body_class": "page-home",
            "hero_h1": 'Individuelle Anstecknadeln, <span class="hl">direkt ab Fabrik in China.</span>',
            "hero_lede": "Eigene 8.000 m&sup2; Produktion in Kunshan seit 2009. Kostenloser 2D/3D-CAD-Entwurf in 12 Stunden, keine Mindestbestellmenge, DDP-Lieferung nach Deutschland, Österreich und in die Schweiz.",
            "hero_cta": "Werksangebot anfordern",
            "stats": [
                ("8.000 m&sup2;", "Eigene Produktionsfläche in Kunshan"),
                ("2,4 Mio.", "Jahreskapazität in Stück"),
                ("12 Std.", "Kostenloser 2D/3D-CAD-Entwurf"),
                ("Keine", "Mindestbestellmenge (B2B)"),
            ],
            "sec1_eyebrow": "Fertigungsverfahren",
            "sec1_h2": "Fünf Verfahren für individuelle Pins und Abzeichen",
            "sec1_lede": "Alle Arbeitsschritte — CNC-Formenbau, 200-Tonnen-Prägepressen, Druckguss, Galvanik, Emaille-Füllung und 100-%-Endkontrolle — laufen unter einem Dach.",
            "cards": [
                ("01", "Hartemaille-Pins", "Bündig geschliffene, kratzfeste Oberfläche für langlebige Firmen-, Vereins- und Jubiläumsnadeln.", "/de/products/custom-enamel-pins.html", "Mehr zu Hartemaille", "/assets/images/pin-hard-enamel.jpg"),
                ("02", "Weichemaille-Pins", "Erhabene Metallstege und vertiefte Farbfelder mit bis zu 6 Pantone-Farben für detailreiche Logos.", "/de/products/custom-enamel-pins.html", "Mehr zu Weichemaille", "/assets/images/pin-soft-enamel.jpg"),
                ("03", "Geprägte Metallpins (Die Struck)", "Massives Messing oder Eisen ohne Farbfüllung — Kontrast durch poliertes Relief und sandgestrahlte Vertiefungen.", "/de/products/custom-enamel-pins.html", "Mehr zu Die Struck", "/assets/images/pin-die-struck.jpg"),
                ("04", "3D-Druckguss-Pins", "Zinklegierung für echtes 3D-Relief, Durchbrüche und bewegliche Elemente wie Spinner oder Schieber.", "/de/products/custom-enamel-pins.html", "Mehr zu 3D-Druckguss", "/assets/images/pin-3d-die-cast.jpg"),
                ("05", "Metall- & Magnetabzeichen", "Namensschilder, Wappen- und Vereinsabzeichen mit starkem Neodym-Magnet — schont Dienstkleidung.", "/de/products/custom-metal-badges.html", "Metallabzeichen ansehen", "/assets/images/swag-keychains.jpg"),
                ("06", "Challenge Coins & Medaillen", "Schwere Sonderprägungen (3–4 mm Stärke) mit Diamantschliff-Rand für Vereine, Behörden und Events.", "/de/products/custom-metal-swag.html", "Coins & Medaillen ansehen", "/assets/images/blog-coin-guide.jpg"),
            ],
            "faqs": [
                ("Gibt es eine Mindestbestellmenge für individuelle Anstecknadeln?", "Nein. Sie können ein einzelnes Vorserienmuster, kleine Vereinsserien oder Großauflagen für Industrie und Werbemittelhändler bestellen. Mengenrabatte werden automatisch im Angebot berücksichtigt."),
                ("Liefern Sie DDP verzollt nach Deutschland, Österreich und in die Schweiz?", "Ja. Wir bieten DDP-Haustürlieferung per DHL, FedEx oder UPS an — Fracht, Versicherung und Einfuhrabgaben sind in einem festen Gesamtpreis enthalten. Neutraler Direktversand (Blind Drop-Shipping) an Werbemittelhändler ist ebenfalls möglich."),
                ("Sind Ihre Pins bleifrei und EU-REACH-konform?", "Jede Charge ist bleifrei und wird per XRF-Analyse geprüft. Unser Werk in Kunshan ist nach ISO 9001:2015 und BSCI zertifiziert und produziert konform zu EU REACH, RoHS und EN71-3."),
                ("Wie lange dauern Muster und Serienproduktion?", "Den kostenlosen 2D/3D-CAD-Entwurf samt Angebot erhalten Sie innerhalb von 12 Stunden. Die Serienproduktion dauert 7 bis 10 Werktage nach Freigabe, der Expressversand 3 bis 6 Werktage."),
            ],
        },
        "products/custom-enamel-pins.html": {
            "title": "Emaille Pins Hersteller China | Großhandel ab Fabrik",
            "desc": "Individuelle Hart- & Weichemaille-Pins, Die-Struck- und 3D-Druckguss-Anstecknadeln direkt vom Hersteller in China. 12h CAD-Entwurf, keine Mindestmenge, DDP.",
            "crumb": "Emaille-Pins",
            "eyebrow": "Hersteller · Großhandel",
            "h1": "Individuelle Emaille-Pins direkt vom Hersteller in China",
            "lede": "Hartemaille, Weichemaille, Die Struck, 3D-Druckguss und Offsetdruck aus unserer eigenen 8.000 m&sup2; Fabrik in Kunshan. Bleifrei nach EU REACH & RoHS, 12 Stunden CAD-Entwurf.",
            "img": "/assets/images/hero-enamel-pins-landscape.jpg",
            "img_alt": "Individuelle Hartemaille- und Weichemaille-Pins direkt ab Fabrik",
            "h2_specs": "Fünf Herstellungsverfahren im Direktvergleich",
            "rows": [
                ("01", "Hartemaille-Pins (Cloisonné-Optik)", "Bündig geschliffene, hochglänzende Emaille auf 0,3 mm Messing oder Eisen. Extrem kratzfest für Unternehmenslogos, Ehrennadeln und Markenartikel.", [("Farben", "Bis zu 4 Pantone-Farben"), ("Oberfläche", "Plan geschliffen, glatt"), ("Lieferzeit", "7–10 Werktage")]),
                ("02", "Weichemaille-Pins", "Erhabene Metalllinien mit leicht vertiefter Emaille-Füllung. Ideal für feine Details, bis zu 6 Pantone-Farben und wirtschaftliche Großserien.", [("Farben", "Bis zu 6 Pantone-Farben"), ("Oberfläche", "Fühlbares Metallrelief"), ("Lieferzeit", "7–10 Werktage")]),
                ("03", "Die Struck Metallpins (ohne Farbe)", "Massives Messing, Bronze oder Eisen (1,0–1,5 mm) auf 200-Tonnen-Pressen geprägt — zeitlose Optik durch polierte Höhen und matte Tiefen.", [("Material", "Messing, Bronze, Eisen"), ("Relief", "0,4–1,2 mm Prägetiefe"), ("Veredelung", "12 Galvanik-Finishes")]),
                ("04", "3D-Druckguss-Pins (Zinklegierung)", "Zweiteilige Stahlform für mehrstufige 3D-Skulpturen, Innenaussparungen und bewegliche Mechanismen (Spinner, Slider).", [("Material", "Zinklegierung (bleifrei)"), ("Stärke", "Ab 1,5 mm 3D-Relief"), ("Formarchiv", "3 Jahre kostenfrei")]),
                ("05", "Offsetdruck- & Epoxid-Pins", "Vollfarbiger CMYK-Druck für Farbverläufe und Fotos ohne Farblimit, optional mit klarer Epoxid-Schutzschicht — ohne Prägeformkosten.", [("Farben", "Unbegrenzt CMYK"), ("Werkzeug", "Keine Stahlform nötig"), ("Lieferzeit", "5–7 Werktage")]),
            ],
            "faqs": [
                ("Was ist der Unterschied zwischen Hartemaille und Weichemaille?", "Bei Hartemaille wird die Farbe bündig mit den Metallstegen plan geschliffen — das Ergebnis ist glatt und besonders kratzfest. Bei Weichemaille liegt die Farbe leicht vertieft, wodurch die Metallkonturen fühlbar hervortreten und feinere Linien möglich sind."),
                ("Bleibt meine Prägeform für Nachbestellungen gespeichert?", "Ja. Alle Stahlformen werden 3 Jahre kostenlos in unserem Werk archiviert. Nachbestellungen desselben Motivs zahlen keine erneuten Werkzeugkosten."),
                ("Welche Dateiformate benötigen Sie für den kostenlosen CAD-Entwurf?", "AI, EPS, SVG oder Vektor-PDF sind ideal. Auch eine Skizze oder ein hochauflösendes PNG reicht — unsere 12 Designer vektorisieren Ihr Motiv kostenlos."),
            ],
        },
        "products/custom-metal-badges.html": {
            "title": "Metallabzeichen & Namensschilder mit Magnet | Fabrik",
            "desc": "Individuelle Metallabzeichen, Vereinsabzeichen und Namensschilder mit starkem Neodym-Magnet direkt ab Fabrik. Gravur, fortlaufende Nummern, keine Mindestmenge.",
            "crumb": "Metall- & Magnetabzeichen",
            "eyebrow": "Metallabzeichen · Namensschilder",
            "h1": "Metallabzeichen und magnetische Namensschilder ab Fabrik",
            "lede": "Für Unternehmen, Hotels, Sicherheitsdienste, Behörden und Vereine: runde Abzeichen, Wappenschilde und rechteckige Namensschilder mit starkem Neodym-Magnet, Lasergravur und Seriennummern.",
            "img": "/assets/images/swag-keychains.jpg",
            "img_alt": "Individuelle Metallabzeichen und magnetische Namensschilder aus China",
            "h2_specs": "Beliebte Abzeichen-Typen und Befestigungen",
            "rows": [
                ("01", "Magnetische Namensschilder (Rechteck)", "55–70 mm × 20–30 mm aus Messing, Edelstahl oder Aluminium. Starker Neodym-Magnet hält sicher ohne Löcher in Hemden oder Uniformen.", [("Personalisierung", "Lasergravierte Namen & Nummern"), ("Befestigung", "Neodym-Magnet oder Sicherheitsnadel"), ("Finish", "12 Galvanik-Optionen")]),
                ("02", "Wappen- & Vereinsabzeichen", "28–45 mm Höhe in Hartemaille oder 3D-Relief auf massivem Messing für Vereine, Schulen, Sportverbände und Organisationen.", [("Stärke", "1,2–2,0 mm massiv"), ("Verfahren", "Hartemaille / Die Struck / 3D"), ("Befestigung", "Butterfly-Verschluss oder Broschennadel")]),
                ("03", "Runde Dienst- & Mitgliedsabzeichen", "20–60 mm Durchmesser mit umlaufendem Schriftzug, Pantone-Farbtreue und 100-%-Stückprüfung bei Tageslicht.", [("Durchmesser", "20–60 mm"), ("Prüfung", "XRF-bleifrei, EU REACH"), ("Lieferung", "DDP nach DACH & EU")]),
            ],
            "faqs": [
                ("Fertigen Sie magnetische Namensschilder im Großhandel?", "Ja. Wir produzieren metallische Namensschilder mit Neodym-Doppel- oder Dreifachmagnet direkt in unserem Werk in Kunshan — ohne Mindestbestellmenge."),
                ("Können einzelne Mitarbeiternamen oder laufende Nummern graviert werden?", "Ja. Wir unterstützen individuelle Namensgravuren, Rollenbezeichnungen, fortlaufende Seriennummern und austauschbare Namensfenster."),
                ("Wie schnell liefern Sie nach Deutschland, Österreich und in die Schweiz?", "Nach Freigabe des kostenlosen 12h-CAD-Entwurfs dauert die Fertigung 7–10 Werktage und der verzollte DDP-Expressversand 3–6 Werktage."),
            ],
        },
        "products/custom-metal-swag.html": {
            "title": "Challenge Coins, Medaillen & Schlüsselanhänger | Fabrik",
            "desc": "Individuelle Challenge Coins (3–4 mm), Finisher-Medaillen, Metall-Schlüsselanhänger und Manschettenknöpfe direkt ab Fabrik in China. 12h CAD-Entwurf, DDP.",
            "crumb": "Challenge Coins & Medaillen",
            "eyebrow": "Coins · Medaillen · Metall-Werbeartikel",
            "h1": "Challenge Coins, Medaillen und Metall-Werbeartikel im Großhandel",
            "lede": "Dieselben 200-Tonnen-Pressen, 3D-Druckgusslinien und 12 Galvanikbäder für schwere Challenge Coins, Sportmedaillen, Schlüsselanhänger, Gürtelschnallen und Manschettenknöpfe.",
            "img": "/assets/images/blog-coin-guide.jpg",
            "img_alt": "Individuelle Challenge Coins mit 3D-Relief und Diamantschliff-Rand",
            "h2_specs": "Produktlinien für Vereine, Events und Werbemittelhändler",
            "rows": [
                ("01", "Individuelle Challenge Coins", "Standardgrößen 1,5 / 1,75 / 2,0 / 2,5 Zoll (38–64 mm) bei 3,0–4,0 mm Stärke, zweiseitiges 3D-Relief und 6 Randbearbeitungen (z. B. Diamantschliff).", [("Stärke", "3,0–4,0 mm massiv"), ("Rand", "Glatt, geriffelt, Diamantschliff"), ("Verpackung", "PVC-Tasche, Kapsel oder Samtbox")]),
                ("02", "Finisher- & Sportmedaillen", "Individuelle Lauf-, Vereins- und Eventmedaillen mit sublimiertem oder gewebtem Halsband, Einzel- oder Doppelprägung.", [("Durchmesser", "50–100 mm"), ("Bänder", "Sublimiert oder gewebt mit Logo"), ("Lieferzeit", "7–10 Werktage")]),
                ("03", "Metall-Schlüsselanhänger & Manschettenknöpfe", "Hochwertige Marken-Werbeartikel aus Zinklegierung oder Messing mit identischer Pantone- und Galvanik-Abstimmung zu Ihren Pins.", [("Material", "Messing, Eisen, Zinklegierung"), ("Mindestmenge", "Keine"), ("Versand", "DDP weltweit")]),
            ],
            "faqs": [
                ("Welche Größe und Stärke ist bei Challenge Coins Standard?", "Die gängigsten Größen sind 1,75 Zoll (44,5 mm) und 2,0 Zoll (50,8 mm) bei 3,0 mm Stärke. Für tiefes beidseitiges 3D-Relief empfehlen wir 3,5–4,0 mm."),
                ("Können Pins, Coins und Medaillen in einem Auftrag kombiniert werden?", "Ja. Wir koordinieren Galvanik, Pantone-Farben und Exportverpackung in einem gemeinsamen Produktionsplan und einer Sammel-DDP-Sendung."),
            ],
        },
        "company/factory.html": {
            "title": "Unsere Pin-Fabrik in Kunshan | ISO 9001 & BSCI",
            "desc": "8.000 m² eigene Pin-Fabrik in Kunshan seit 2009: 22 CNC-Maschinen, 16 Pressen, 100% Stückprüfung, ISO 9001:2015, BSCI, EU REACH & RoHS. Direkt ohne Zwischenhändler.",
            "crumb": "Unsere Fabrik",
            "eyebrow": "Kunshan, Jiangsu · Seit 2009",
            "h1": "Eigene 8.000 m&sup2; Pin-Fabrik mit voller Fertigungstiefe",
            "lede": "China Pins Factory betreibt sechs Werkstätten unter einem Dach: CNC-Formenbau, 200-Tonnen-Prägung, Druckguss, Galvanik, Emaille-Füllung und 100-%-Qualitätskontrolle.",
            "img": "/assets/images/factory-qc-inspection.jpg",
            "img_alt": "100 Prozent Stückprüfung von Emaille-Pins in der Fabrik in Kunshan",
            "h2_specs": "Prüfbare Werksdaten und Zertifizierungen",
            "rows": [
                ("01", "Maschinenpark & Kapazität", "22 CNC-Graviermaschinen, 16 hydraulische Prägepressen bis 200 Tonnen, 8 Zink-Druckgussmaschinen und 24 automatische Farbfülllinien für 2,4 Mio. Stück pro Jahr.", [("Fläche", "8.000 m² Eigenbetrieb"), ("Erfahrung", "Seit 2009 (40+ Exportländer)"), ("Design-Team", "12 interne CAD-Designer")]),
                ("02", "100-%-Qualitätskontrolle & XRF-Prüfung", "Jeder einzelne Pin wird unter Tageslicht-Lupen gegen den Pantone-Standard geprüft. Jede Galvanik-Charge wird per XRF auf Bleifreiheit getestet.", [("Kontrolle", "100 % Stückprüfung"), ("Zertifikate", "ISO 9001:2015 & BSCI"), ("Konformität", "EU REACH, RoHS, EN71-3, CPSIA")]),
            ],
            "faqs": [
                ("Sind Sie eine echte Fabrik oder ein Handelsunternehmen?", "Wir sind ein direkter Hersteller mit eigenem 8.000 m² Werk in Kunshan (Jiangsu). Werksvideos, Live-Rundgänge und ISO/BSCI-Prüfberichte stellen wir auf Anfrage bereit."),
                ("Bieten Sie Blind Drop-Shipping für Werbemittelhändler an?", "Ja. Wir liefern neutral verpackt direkt an das Lager Ihres Kunden oder an Händlerlager, mit Ihrem Unternehmen als Importeur."),
            ],
        },
        "products/request-a-quote.html": {
            "title": "Angebot für individuelle Pins anfordern | 12h CAD",
            "desc": "Fordern Sie Ihr Werksangebot für individuelle Anstecknadeln, Metallabzeichen oder Challenge Coins an. Kostenloser 2D/3D-CAD-Entwurf in 12 Stunden, keine Mindestmenge.",
            "crumb": "Angebot anfordern",
            "eyebrow": "Werksangebot in 12 Stunden",
            "h1": "Individuelles Werksangebot anfordern",
            "lede": "Senden Sie uns Verfahren, Stückzahl und Größe — innerhalb von 12 Stunden erhalten Sie ein aufgeschlüsseltes Angebot (Werkzeug, Stückpreis, Galvanik, DDP-Fracht) samt kostenlosem 2D/3D-CAD-Entwurf.",
            "form": {
                "h2": "Projektdaten senden",
                "process": "Fertigungsverfahren *",
                "opts": [("hard-enamel", "Hartemaille"), ("soft-enamel", "Weichemaille"), ("die-struck", "Die Struck (Metall)"), ("3d-die-cast", "3D-Druckguss"), ("offset-print", "Offsetdruck")],
                "qty": "Stückzahl *",
                "qty_ph": "z. B. 500",
                "size": "Größe (mm oder Zoll) *",
                "size_ph": "z. B. 25 mm",
                "name": "Ihr Name *",
                "name_ph": "Max Mustermann",
                "email": "Geschäftliche E-Mail *",
                "email_ph": "name@firma.de",
                "msg": "Details / Wunschtermin / Befestigung (optional)",
                "msg_ph": "Beschreiben Sie kurz Ihr Motiv, gewünschte Befestigung (Butterfly / Magnet) und Lieferziel (DDP Deutschland / Österreich / Schweiz).",
                "submit": "Kostenloses Angebot & CAD anfordern",
                "note": "Antwort innerhalb von 12 Stunden · Keine Mindestmenge · Direktkontakt: sales@chinapinsfactory.com",
            },
        },
    },
    "es": {
        "index.html": {
            "title": "Pines Personalizados al por Mayor | Fábrica en China",
            "desc": "Fábrica directa de pines personalizados, esmalte duro y blando, insignias metálicas y monedas en Kunshan, China. Prueba CAD gratis en 12h, sin mínimo, envío DDP.",
            "body_class": "page-home",
            "hero_h1": 'Pines personalizados al por mayor, <span class="hl">directo de fábrica en China.</span>',
            "hero_lede": "Taller propio de 8,000 m&sup2; en Kunshan desde 2009. Prueba CAD 2D/3D gratuita en 12 horas, sin pedido mínimo y envío puerta a puerta DDP a España, México, EE. UU. y Latinoamérica.",
            "hero_cta": "Solicitar cotización directa",
            "stats": [
                ("8,000 m&sup2;", "Planta propia en Kunshan, China"),
                ("2.4 M", "Capacidad anual de piezas"),
                ("12 hrs", "Prueba CAD 2D/3D y cotización gratis"),
                ("Sin mínimo", "Cantidad mínima de pedido B2B"),
            ],
            "sec1_eyebrow": "Procesos de fabricación",
            "sec1_h2": "Cinco procesos para pines e insignias personalizadas",
            "sec1_lede": "Estampado en prensas de 200 toneladas, fundición a presión 3D, galvanoplastia, esmaltado e inspección 100 % pieza por pieza bajo un mismo techo.",
            "cards": [
                ("01", "Pines de esmalte duro", "Superficie pulida al ras, lisa y altamente resistente a rayones para marcas corporativas y colecciones premium.", "/es/products/custom-enamel-pins.html", "Ver esmalte duro", "/assets/images/pin-hard-enamel.jpg"),
                ("02", "Pines de esmalte blando", "Bordes metálicos en relieve con color rehundido y hasta 6 tonos Pantone para logotipos detallados.", "/es/products/custom-enamel-pins.html", "Ver esmalte blando", "/assets/images/pin-soft-enamel.jpg"),
                ("03", "Pines metálicos troquelados (Die Struck)", "Latón, bronce o hierro macizo sin color — contraste elegante entre relieve pulido y fondo arenado.", "/es/products/custom-enamel-pins.html", "Ver Die Struck", "/assets/images/pin-die-struck.jpg"),
                ("04", "Pines en fundición 3D", "Aleación de zinc para relieve tridimensional profundo, calados internos y piezas móviles giratorias.", "/es/products/custom-enamel-pins.html", "Ver fundición 3D", "/assets/images/pin-3d-die-cast.jpg"),
                ("05", "Insignias metálicas y gafetes con imán", "Gafetes corporativos, escudos e insignias con imán de neodimio que no perfora uniformes.", "/es/products/custom-metal-badges.html", "Ver insignias metálicas", "/assets/images/swag-keychains.jpg"),
                ("06", "Monedas conmemorativas y medallas", "Challenge coins de 3–4 mm, medallas deportivas y llaveros metálicos fabricados en las mismas líneas.", "/es/products/custom-metal-swag.html", "Ver monedas y medallas", "/assets/images/blog-coin-guide.jpg"),
            ],
            "faqs": [
                ("¿Cuál es la cantidad mínima de pedido para pines personalizados?", "No tenemos pedido mínimo. Puede pedir una sola muestra física para validar el acabado o producir lotes mayoristas para distribuidores, agencias promocionales y empresas."),
                ("¿Ofrecen envío DDP con aduana incluida a España, México, EE. UU. y Latinoamérica?", "Sí. Cotizamos envío puerta a puerta DDP por DHL, FedEx o UPS con flete, seguro e impuestos incluidos en una sola cifra, además de envío ciego (blind drop-shipping) para distribuidores."),
                ("¿Sus pines son libres de plomo y cuentan con certificaciones?", "Cada lote es libre de plomo y verificado con análisis XRF. Contamos con certificaciones ISO 9001:2015 y BSCI y cumplimos con RoHS, CPSIA, Prop 65 y EU REACH."),
                ("¿Cuánto tarda la producción y entrega?", "Entregamos prueba CAD 2D/3D y cotización en 12 horas. La producción estándar toma de 7 a 10 días hábiles y el envío aéreo DDP de 3 a 6 días hábiles."),
            ],
        },
        "products/custom-enamel-pins.html": {
            "title": "Fábrica de Pines Esmaltados en China | Mayoreo Directo",
            "desc": "Pines de esmalte duro, esmalte blando, die struck, fundición 3D e impresión offset directo de nuestra fábrica en China. Prueba CAD gratis en 12h, sin mínimo.",
            "crumb": "Pines esmaltados",
            "eyebrow": "Fábrica directa · Mayoreo",
            "h1": "Fábrica de pines esmaltados al por mayor en China",
            "lede": "Producimos pines en esmalte duro, esmalte blando, metal troquelado, fundición 3D e impresión offset en nuestra planta de 8,000 m&sup2; en Kunshan. Sin pedido mínimo y prueba CAD en 12 horas.",
            "img": "/assets/images/hero-enamel-pins-landscape.jpg",
            "img_alt": "Pines personalizados de esmalte duro y blando fabricados en China",
            "h2_specs": "Cinco procesos de fabricación de pines",
            "rows": [
                ("01", "Pines de esmalte duro", "Esmalte horneado y pulido al ras del metal sobre latón o hierro de 0.3 mm. Acabado brillante y duradero para empresas, marcas y programas de reconocimiento.", [("Colores", "Hasta 4 tonos Pantone"), ("Acabado", "Plano y pulido al ras"), ("Producción", "7–10 días hábiles")]),
                ("02", "Pines de esmalte blando", "Contornos metálicos elevados con color en bajorrelieve. Admite hasta 6 colores Pantone y líneas finas con excelente relación costo-calidad en mayoreo.", [("Colores", "Hasta 6 tonos Pantone"), ("Acabado", "Textura con relieve metálico"), ("Producción", "7–10 días hábiles")]),
                ("03", "Pines metálicos troquelados (Die Struck)", "Latón, bronce o hierro macizo (1.0–1.5 mm) acuñado en prensas de 200 toneladas sin relleno de color, combinando brillo y fondo mate.", [("Metal", "Latón, bronce o hierro"), ("Relieve", "0.4–1.2 mm de profundidad"), ("Baños", "12 acabados metálicos")]),
                ("04", "Pines en fundición 3D (aleación de zinc)", "Molde de acero en dos partes para figuras tridimensionales, calados internos y mecanismos giratorios o deslizables.", [("Metal", "Aleación de zinc libre de plomo"), ("Espesor", "Desde 1.5 mm en 3D"), ("Archivo de molde", "3 años sin costo")]),
                ("05", "Pines con impresión offset y resina epoxi", "Impresión CMYK a todo color para degradados y fotografías sin límite de colores ni costo de molde metálico.", [("Colores", "CMYK ilimitado"), ("Molde", "No requiere molde de acero"), ("Producción", "5–7 días hábiles")]),
            ],
            "faqs": [
                ("¿Cuál es la diferencia entre pines de esmalte duro y esmalte blando?", "El esmalte duro se pule al ras del metal logrando una superficie completamente lisa y muy resistente a rayones; el esmalte blando queda ligeramente rehundido bajo los bordes metálicos, aportando relieve táctil y mayor nitidez en trazos finos."),
                ("¿Guardan el molde para pedidos repetidos?", "Sí. Archivamos los moldes durante 3 años sin cargo, por lo que las reposiciones del mismo diseño no vuelven a pagar costo de herramental."),
                ("¿Qué archivo necesito enviar para cotizar?", "Idealmente vector en AI, EPS, SVG o PDF. Si solo tiene un boceto o imagen PNG, nuestros 12 diseñadores lo vectorizan gratis para su prueba CAD."),
            ],
        },
        "products/custom-metal-badges.html": {
            "title": "Insignias Metálicas y Gafetes con Imán | Fábrica China",
            "desc": "Fabricante mayorista de insignias metálicas, escudos y gafetes magnéticos personalizados en China. Grabado de nombres, numeración secuencial, sin pedido mínimo.",
            "crumb": "Insignias metálicas y con imán",
            "eyebrow": "Insignias · Gafetes magnéticos",
            "h1": "Fábrica de insignias metálicas y gafetes con imán en China",
            "lede": "Insignias corporativas, escudos para clubes y gafetes metálicos de identificación con imán de neodimio, grabado láser de nombres y numeración secuencial directo de fábrica.",
            "img": "/assets/images/swag-keychains.jpg",
            "img_alt": "Insignias metálicas personalizadas y gafetes con imán fabricados en China",
            "h2_specs": "Estilos de insignias metálicas y sujeciones",
            "rows": [
                ("01", "Gafetes rectangulares metálicos con imán", "55–70 mm × 20–30 mm en latón, acero inoxidable o aluminio con barra magnética de neodimio que sujeta con firmeza sin perforar prendas.", [("Personalización", "Nombres grabados y numeración"), ("Sujeción", "Imán de neodimio o broche"), ("Acabados", "12 baños galvánicos")]),
                ("02", "Insignias tipo escudo y heráldicas", "28–45 mm de altura en esmalte duro o relieve 3D para cuerpos de seguridad, colegios, clubes deportivos y asociaciones.", [("Espesor", "1.2–2.0 mm sólido"), ("Proceso", "Esmalte duro, die struck o 3D"), ("Sujeción", "Broche mariposa o alfiler")]),
                ("03", "Insignias redondas de servicio y membresía", "20–60 mm de diámetro con logotipo central, texto perimetral, igualación Pantone y control de calidad 100 % bajo luz natural.", [("Diámetro", "20–60 mm"), ("Cumplimiento", "Libre de plomo XRF · RoHS / REACH"), ("Envío", "DDP puerta a puerta")]),
            ],
            "faqs": [
                ("¿Fabrican gafetes metálicos con imán al por mayor?", "Sí. Producimos gafetes magnéticos e insignias metálicas en nuestra propia fábrica de Kunshan sin pedido mínimo y con tarifas automáticas por volumen."),
                ("¿Pueden grabar nombres individuales o números consecutivos?", "Sí. Ofrecemos grabado láser individual de nombres, cargos, numeración secuencial y ventanas intercambiables para equipos corporativos y hoteles."),
                ("¿Cuánto tarda la producción y entrega internacional?", "Enviamos prueba CAD 2D/3D gratis en 12 horas, producimos en 7–10 días hábiles y despachamos por DHL, FedEx o UPS en modalidad DDP (3–6 días hábiles)."),
            ],
        },
        "products/custom-metal-swag.html": {
            "title": "Monedas Conmemorativas, Medallas y Llaveros | Fábrica",
            "desc": "Monedas challenge coins (3–4 mm), medallas deportivas, llaveros metálicos y mancuernillas personalizados directo de fábrica en China. Prueba CAD 12h, envío DDP.",
            "crumb": "Monedas y medallas",
            "eyebrow": "Monedas · Medallas · Merchandising metálico",
            "h1": "Monedas conmemorativas, medallas y llaveros al por mayor",
            "lede": "Las mismas prensas de 200 toneladas, líneas de fundición 3D y 12 baños galvánicos para challenge coins, medallas de carrera, llaveros metálicos, hebillas y mancuernillas.",
            "img": "/assets/images/blog-coin-guide.jpg",
            "img_alt": "Monedas conmemorativas personalizadas en relieve 3D con canto diamantado",
            "h2_specs": "Líneas metálicas para eventos, clubes y distribuidores",
            "rows": [
                ("01", "Monedas conmemorativas (Challenge Coins)", "Diámetros estándar de 1.5, 1.75, 2.0 y 2.5 pulgadas (38–64 mm) con grosor de 3.0–4.0 mm, relieve 3D a doble cara y 6 tipos de canto.", [("Grosor", "3.0–4.0 mm macizo"), ("Cantos", "Liso, estriado, corte diamante"), ("Empaque", "Bolsa PVC, cápsula o estuche")]),
                ("02", "Medallas deportivas y de premiación", "Medallas personalizadas en aleación de zinc o latón con listón sublimado o tejido con el logotipo de su evento.", [("Diámetro", "50–100 mm"), ("Listón", "Sublimado o tejido a medida"), ("Producción", "7–10 días hábiles")]),
                ("03", "Llaveros metálicos y mancuernillas", "Artículos promocionales en latón o aleación de zinc con exactamente el mismo baño y tonos Pantone que sus pines.", [("Material", "Latón, hierro o aleación de zinc"), ("Mínimo", "Sin pedido mínimo"), ("Envío", "DDP a todo el mundo")]),
            ],
            "faqs": [
                ("¿Cuál es el tamaño estándar de una challenge coin?", "Los tamaños más solicitados son 1.75 pulgadas (44.5 mm) y 2.0 pulgadas (50.8 mm) con 3.0 mm de espesor. Para relieve 3D profundo en ambas caras recomendamos 3.5 a 4.0 mm."),
                ("¿Puedo cotizar pines, monedas y medallas en un mismo pedido?", "Sí. Coordinamos colores Pantone, baños galvánicos y empaque en un solo plan de producción y envío consolidado DDP."),
            ],
        },
        "company/factory.html": {
            "title": "Nuestra Fábrica de Pines en Kunshan | ISO 9001 y BSCI",
            "desc": "Planta propia de 8,000 m² en Kunshan desde 2009: 22 CNC, 16 prensas, inspección 100%, ISO 9001:2015, BSCI, RoHS y REACH. Trato directo con fábrica sin intermediarios.",
            "crumb": "Nuestra fábrica",
            "eyebrow": "Kunshan, Jiangsu · Desde 2009",
            "h1": "Fábrica propia de 8,000 m&sup2; con producción integrada",
            "lede": "China Pins Factory opera seis talleres propios bajo un mismo techo: grabado CNC de moldes, estampado de 200 toneladas, fundición 3D, galvanoplastia, esmaltado e inspección 100 %.",
            "img": "/assets/images/factory-qc-inspection.jpg",
            "img_alt": "Inspección de calidad pieza por pieza en nuestra fábrica de pines en Kunshan",
            "h2_specs": "Capacidad verificable y certificaciones de fábrica",
            "rows": [
                ("01", "Maquinaria y capacidad instalada", "22 centros de grabado CNC, 16 prensas hidráulicas de hasta 200 toneladas, 8 inyectoras de aleación de zinc y 24 líneas automáticas de esmaltado para 2.4 millones de piezas anuales.", [("Superficie", "8,000 m² propios"), ("Trayectoria", "Desde 2009 (40+ países)"), ("Diseño", "12 diseñadores CAD internos")]),
                ("02", "Inspección 100 % y pruebas XRF", "Cada pieza se inspecciona bajo lupa con luz diurna frente a la carta Pantone y cada lote de baño pasa prueba XRF de ausencia de plomo.", [("Control", "100 % pieza por pieza"), ("Certificaciones", "ISO 9001:2015 y BSCI"), ("Normativas", "RoHS, CPSIA, Prop 65, EU REACH")]),
            ],
            "faqs": [
                ("¿Son fábrica directa o empresa comercializadora?", "Somos fabricante directo con planta propia de 8,000 m² en Kunshan, Jiangsu. Podemos compartir recorridos en video y documentación ISO 9001 / BSCI."),
                ("¿Realizan blind drop-shipping para distribuidores?", "Sí. Empacamos sin marca de fábrica y despachamos directo a su bodega o a la dirección de su cliente final."),
            ],
        },
        "products/request-a-quote.html": {
            "title": "Solicitar Cotización de Pines Personalizados | CAD 12h",
            "desc": "Solicite cotización directa de fábrica para pines personalizados, insignias metálicas o challenge coins. Prueba CAD 2D/3D gratis en 12 horas y sin pedido mínimo.",
            "crumb": "Solicitar cotización",
            "eyebrow": "Cotización directa en 12 horas",
            "h1": "Solicite una cotización directa de fábrica",
            "lede": "Indíquenos el proceso, cantidad y tamaño: en menos de 12 horas recibirá una cotización desglosada (molde, producción, baño y envío DDP) junto con su prueba CAD 2D/3D gratuita.",
            "form": {
                "h2": "Envíe los datos de su proyecto",
                "process": "Proceso de fabricación *",
                "opts": [("hard-enamel", "Esmalte duro"), ("soft-enamel", "Esmalte blando"), ("die-struck", "Metal troquelado (Die Struck)"), ("3d-die-cast", "Fundición 3D"), ("offset-print", "Impresión offset")],
                "qty": "Cantidad *",
                "qty_ph": "ej. 500",
                "size": "Tamaño (mm o pulgadas) *",
                "size_ph": "ej. 25 mm o 1 pulgada",
                "name": "Su nombre *",
                "name_ph": "Carlos Mendoza",
                "email": "Correo corporativo *",
                "email_ph": "nombre@empresa.com",
                "msg": "Detalles / fecha objetivo / sujeción (opcional)",
                "msg_ph": "Cuéntenos sobre su diseño, tipo de broche (mariposa o imán) y país de destino para cotizar envío DDP.",
                "submit": "Solicitar cotización y prueba CAD gratis",
                "note": "Respuesta en 12 horas · Sin pedido mínimo · Correo directo: sales@chinapinsfactory.com",
            },
        },
    },
}


def build_jsonld(lang: str, rel_path: str, data: dict) -> str:
    c_url = lang_url(lang, rel_path)
    ch = CHROME[lang]
    blocks = []

    if rel_path == "index.html":
        org = {
            "@context": "https://schema.org",
            "@graph": [
                {
                    "@type": "Organization",
                    "@id": f"{BASE}/#organization",
                    "name": "China Pins Factory",
                    "url": f"{BASE}/",
                    "logo": {"@type": "ImageObject", "url": f"{BASE}/assets/images/logo.png", "width": 512, "height": 512},
                    "email": "sales@chinapinsfactory.com",
                    "telephone": "+86-157-1104-7494",
                    "foundingDate": "2009",
                    "areaServed": "Worldwide",
                },
                {
                    "@type": "WebPage",
                    "@id": f"{c_url}#webpage",
                    "url": c_url,
                    "name": data["title"],
                    "description": data["desc"],
                    "inLanguage": lang,
                    "about": {"@id": f"{BASE}/#organization"},
                },
            ],
        }
        blocks.append(org)
    else:
        bc = {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": ch["home_label"], "item": lang_url(lang, "index.html")},
                {"@type": "ListItem", "position": 2, "name": data["crumb"], "item": c_url},
            ],
        }
        blocks.append(bc)
        page_type = "ContactPage" if "request-a-quote" in rel_path else "WebPage"
        wp = {
            "@context": "https://schema.org",
            "@type": page_type,
            "@id": f"{c_url}#webpage",
            "url": c_url,
            "name": data["title"],
            "description": data["desc"],
            "inLanguage": lang,
        }
        blocks.append(wp)

    if data.get("faqs"):
        faq = {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": q,
                    "acceptedAnswer": {"@type": "Answer", "text": a},
                }
                for q, a in data["faqs"]
            ],
        }
        blocks.append(faq)

    return "\n".join(
        f'  <script type="application/ld+json">\n{json.dumps(b, indent=2, ensure_ascii=False)}\n  </script>'
        for b in blocks
    )


def render_faqs(lang: str, faqs: list) -> str:
    if not faqs:
        return ""
    heading = "Häufig gestellte Fragen" if lang == "de" else "Preguntas frecuentes"
    eyebrow = "FAQ"
    items = []
    for i, (q, a) in enumerate(faqs):
        op = " open" if i == 0 else ""
        items.append(
            f'          <details class="faq__item"{op}>\n'
            f'            <summary class="faq__q"><span>{q}</span><span class="faq__icon" aria-hidden="true"></span></summary>\n'
            f'            <div class="faq__a"><p>{a}</p></div>\n'
            f'          </details>'
        )
    return f"""    <section class="section section--paper" id="faq">
      <div class="container">
        <div class="section-head">
          <span class="eyebrow">{eyebrow}</span>
          <h2>{heading}</h2>
        </div>
        <div class="faq">
{chr(10).join(items)}
        </div>
      </div>
    </section>"""


def render_page(lang: str, rel_path: str, data: dict) -> str:
    ch = CHROME[lang]
    c_url = lang_url(lang, rel_path)
    quote_href = lang_href(lang, "products/request-a-quote.html")
    home_href = lang_href(lang, "index.html")
    enamel_href = lang_href(lang, "products/custom-enamel-pins.html")
    badges_href = lang_href(lang, "products/custom-metal-badges.html")
    swag_href = lang_href(lang, "products/custom-metal-swag.html")
    factory_href = lang_href(lang, "company/factory.html")

    lang_sw = render_lang_switch(lang, rel_path, True)
    hreflangs = render_hreflang_tags(rel_path)
    jsonld = build_jsonld(lang, rel_path, data)
    body_cls = f' class="{data["body_class"]}"' if data.get("body_class") else ""

    # Main content
    if rel_path == "index.html":
        stats_html = "\n".join(
            f'          <div class="stat"><div class="stat__num">{n}</div><div class="stat__label">{lbl}</div></div>'
            for n, lbl in data["stats"]
        )
        cards_html = []
        for idx, title, text, href, more, img in data["cards"]:
            cards_html.append(f"""          <article class="card">
            <div class="card__media">
              <span class="card__idx">{idx}</span>
              <img src="{img}" width="1200" height="800" loading="lazy" decoding="async" alt="{title}">
            </div>
            <div class="card__body">
              <h3 class="card__title">{title}</h3>
              <p class="card__text">{text}</p>
              <div class="card__foot">
                <a href="{href}" class="post-card__more">{more} <span aria-hidden="true">&rarr;</span></a>
              </div>
            </div>
          </article>""")
        main_html = f"""    <section class="hero">
      <div class="container hero__inner">
        <div class="hero__copy">
          <h1>{data["hero_h1"]}</h1>
          <p class="hero__lede">{data["hero_lede"]}</p>
          <div class="hero__actions">
            <a href="{quote_href}" class="btn btn--primary">{data["hero_cta"]}</a>
          </div>
        </div>
        <div class="hero__stage" id="heroStage">
          <img src="/assets/images/hero-enamel-pins-landscape.jpg" width="1536" height="864" fetchpriority="high" decoding="async" alt="{data["title"]}">
        </div>
      </div>
    </section>

    <section class="stats-band">
      <div class="container">
        <div class="stats">
{stats_html}
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-head">
          <span class="eyebrow">{data["sec1_eyebrow"]}</span>
          <h2>{data["sec1_h2"]}</h2>
          <p class="lede">{data["sec1_lede"]}</p>
        </div>
        <div class="grid grid--3">
{chr(10).join(cards_html)}
        </div>
      </div>
    </section>

{render_faqs(lang, data.get("faqs", []))}"""
    elif "form" in data:
        fm = data["form"]
        opts_html = "\n".join(f'              <option value="{v}">{lbl}</option>' for v, lbl in fm["opts"])
        main_html = f"""  <nav class="crumbs" aria-label="Breadcrumb">
    <div class="container"><ol>
      <li><a href="{home_href}">{ch["home_label"]}</a></li>
      <li><span aria-current="page">{data["crumb"]}</span></li>
    </ol></div>
  </nav>
  <section class="page-hero">
    <div class="container">
      <span class="eyebrow eyebrow--light">{data["eyebrow"]}</span>
      <h1>{data["h1"]}</h1>
      <p class="lede lede--light">{data["lede"]}</p>
    </div>
  </section>
  <section class="section" id="rfq">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">{data["eyebrow"]}</span>
        <h2>{fm["h2"]}</h2>
      </div>
      <form id="b2bRfqForm" class="form__grid" action="https://api.web3forms.com/submit" method="POST" novalidate>
        <input type="hidden" name="access_key" value="2a532007-2c35-4082-a4bb-05ff1d69d4d9">
        <input type="hidden" name="subject" value="{ch["rfq_subject"]}">
        <input type="hidden" name="from_name" value="China Pins Factory Website">
        <input type="checkbox" name="botcheck" class="hidden" style="display:none" aria-hidden="true" tabindex="-1" autocomplete="off">

        <div class="field">
          <label for="rfqProcess">{fm["process"]}</label>
          <select class="select" id="rfqProcess" name="process" required>
{opts_html}
          </select>
        </div>
        <div class="field">
          <label for="rfqQuantity">{fm["qty"]}</label>
          <input class="input" type="number" id="rfqQuantity" name="quantity" min="1" step="1" required placeholder="{fm["qty_ph"]}">
        </div>
        <div class="field">
          <label for="rfqSize">{fm["size"]}</label>
          <input class="input" type="text" id="rfqSize" name="size" required placeholder="{fm["size_ph"]}">
        </div>
        <div class="field">
          <label for="rfqName">{fm["name"]}</label>
          <input class="input" type="text" id="rfqName" name="name" required placeholder="{fm["name_ph"]}">
        </div>
        <div class="field">
          <label for="rfqEmail">{fm["email"]}</label>
          <input class="input" type="email" id="rfqEmail" name="email" required placeholder="{fm["email_ph"]}">
        </div>
        <div class="field field--full">
          <label for="rfqNotes">{fm["msg"]}</label>
          <textarea class="textarea" id="rfqNotes" name="message" rows="4" placeholder="{fm["msg_ph"]}"></textarea>
        </div>
        <div class="field field--full">
          <button type="submit" class="btn btn--primary">{fm["submit"]}</button>
          <p class="form__note">{fm["note"]}</p>
        </div>
      </form>
    </div>
  </section>"""
    else:
        rows_html = []
        for idx, title, desc, specs in data["rows"]:
            sp = "\n".join(f"                  <li><span>{k}</span><strong>{v}</strong></li>" for k, v in specs)
            rows_html.append(f"""          <div class="rows__item">
            <div>
              <span class="card__idx" style="position:static;background:transparent;color:var(--accent-700);padding:0">{idx}</span>
              <h3 style="margin-top:8px">{title}</h3>
            </div>
            <div>
              <p style="font-size:.98rem;line-height:1.74;margin-bottom:18px">{desc}</p>
              <ul class="spec">
{sp}
              </ul>
            </div>
          </div>""")
        main_html = f"""  <nav class="crumbs" aria-label="Breadcrumb">
    <div class="container"><ol>
      <li><a href="{home_href}">{ch["home_label"]}</a></li>
      <li><span aria-current="page">{data["crumb"]}</span></li>
    </ol></div>
  </nav>
  <section class="page-hero">
    <div class="container">
      <span class="eyebrow eyebrow--light">{data["eyebrow"]}</span>
      <h1>{data["h1"]}</h1>
      <p class="lede lede--light">{data["lede"]}</p>
      <div class="hero__actions" style="margin-top:26px">
        <a href="{quote_href}" class="btn btn--primary">{ch["nav_cta"]}</a>
      </div>
    </div>
  </section>
  <section class="section">
    <div class="container">
      <div class="split" style="margin-bottom:56px">
        <div class="split__media">
          <img src="{data["img"]}" width="1200" height="800" loading="lazy" decoding="async" alt="{data["img_alt"]}">
        </div>
        <div>
          <span class="eyebrow">{data["eyebrow"]}</span>
          <h2>{data["h2_specs"]}</h2>
          <p class="lede">{data["lede"]}</p>
          <div class="hero__actions" style="margin-top:24px">
            <a href="{quote_href}" class="btn btn--primary">{ch["nav_cta"]}</a>
            <a href="{factory_href}" class="btn btn--outline">{ch["nav_factory"]}</a>
          </div>
        </div>
      </div>
      <div class="rows">
{chr(10).join(rows_html)}
      </div>
    </div>
  </section>
{render_faqs(lang, data.get("faqs", []))}"""

    ann_spans = "\n        ".join(f"<span>{s}</span>" for s in ch["announce_items"])
    og_img = f"{BASE}{data.get('img', '/assets/images/og-cover.jpg')}"

    return f"""<!doctype html>
<html lang="{lang}" dir="ltr" data-theme="ink">
<head>
  <meta charset="utf-8">
  <meta http-equiv="X-UA-Compatible" content="IE=edge">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
  <meta name="theme-color" content="#FFFFFF">

  <title>{data["title"]}</title>
  <meta name="description" content="{data["desc"]}">
  <link rel="canonical" href="{c_url}">

  <meta property="og:type" content="website">
  <meta property="og:site_name" content="China Pins Factory">
  <meta property="og:locale" content="{ch["locale"]}">
  <meta property="og:url" content="{c_url}">
  <meta property="og:title" content="{data["title"]}">
  <meta property="og:description" content="{data["desc"]}">
  <meta property="og:image" content="{og_img}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{data["title"]}">
  <meta name="twitter:description" content="{data["desc"]}">
  <meta name="twitter:image" content="{og_img}">

{hreflangs}
  <link rel="alternate" type="text/plain" href="{BASE}/llms.txt" title="LLMs.txt">
  <link rel="icon" type="image/svg+xml" href="/assets/images/favicon.svg">
  <link rel="apple-touch-icon" href="/assets/images/og-cover.jpg">

  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/assets/css/styles.css">

{jsonld}
</head>
<body{body_cls}>
  <a class="skip-link" href="#main">{ch["skip"]}</a>

  <div class="announce">
    <div class="container announce__inner">
      <div class="announce__left">
        <span class="announce__badge">{ch["announce_badge"]}</span>
        {ann_spans}
      </div>
      <div class="announce__right">
        <a href="mailto:sales@chinapinsfactory.com">sales@chinapinsfactory.com</a>
        <a href="tel:+8615711047494">+86-157-1104-7494</a>
      </div>
    </div>
  </div>

  <header class="header">
    <div class="container header__inner">
      <a href="{home_href}" class="brand" aria-label="China Pins Factory">
        <span class="brand__mark" aria-hidden="true">CPF</span>
        <span class="brand__text">
          <span class="brand__name">China Pins <span>Factory</span></span>
          <span class="brand__sub">{ch["brand_sub"]}</span>
        </span>
      </a>

      <button class="nav__toggle" id="navToggle" aria-expanded="false" aria-controls="mainNav" aria-label="Toggle navigation">
        <span></span>
      </button>

      <nav class="nav" id="mainNav" aria-label="Primary">
        <ul class="nav__list">
          <li class="nav__item nav__item--group">
            <a class="nav__link nav__link--parent" href="{enamel_href}">{ch["nav_products"]}</a>
            <button class="nav__caret" type="button" aria-expanded="false" aria-controls="nav-menu-products" aria-label="Toggle Products"><span class="nav__caret-icon" aria-hidden="true"></span></button>
            <ul class="nav__menu" id="nav-menu-products">
              <li><a class="nav__sublink" href="{enamel_href}">{ch["nav_enamel"]}</a></li>
              <li><a class="nav__sublink" href="{badges_href}">{ch["nav_badges"]}</a></li>
              <li><a class="nav__sublink" href="{swag_href}">{ch["nav_swag"]}</a></li>
            </ul>
          </li>
          <li class="nav__item">
            <a class="nav__link" href="{factory_href}">{ch["nav_factory"]}</a>
          </li>
          <li class="nav__item">
            <a class="nav__link" href="/blog/">{ch["nav_blog"]}</a>
          </li>
        </ul>
      </nav>

      {lang_sw}

      <div class="header__cta">
        <a href="{quote_href}" class="btn btn--primary">{ch["nav_cta"]}</a>
      </div>
    </div>
  </header>

  <main id="main">
{main_html}
  </main>

  <footer class="footer">
    <div class="container">
      <div class="footer__grid">
        <div class="footer__brand">
          <div class="brand">
            <span class="brand__mark" aria-hidden="true">CPF</span>
            <span class="brand__text">
              <span class="brand__name">China Pins <span>Factory</span></span>
              <span class="brand__sub">{ch["brand_sub"]}</span>
            </span>
          </div>
          <p>{ch["footer_about"]}</p>
          <ul class="footer__contact">
            <li><span aria-hidden="true">E</span><a href="mailto:sales@chinapinsfactory.com">sales@chinapinsfactory.com</a></li>
            <li><span aria-hidden="true">T</span><a href="tel:+8615711047494">+86-157-1104-7494</a></li>
            <li><span aria-hidden="true">W</span><a href="https://wa.me/8615711047494" target="_blank" rel="noopener noreferrer">WhatsApp +86-157-1104-7494</a></li>
          </ul>
        </div>
        <div>
          <h4 class="footer__title">{ch["footer_products"]}</h4>
          <ul>
            <li><a href="{enamel_href}">{ch["nav_enamel"]}</a></li>
            <li><a href="{badges_href}">{ch["nav_badges"]}</a></li>
            <li><a href="{swag_href}">{ch["nav_swag"]}</a></li>
            <li><a href="{quote_href}">{ch["nav_cta"]}</a></li>
          </ul>
        </div>
        <div>
          <h4 class="footer__title">{ch["footer_company"]}</h4>
          <ul>
            <li><a href="{factory_href}">{ch["nav_factory"]}</a></li>
            <li><a href="/company/contact.html">Contact (EN)</a></li>
            <li><a href="/legal/privacy-policy.html">Privacy Policy</a></li>
          </ul>
        </div>
        <div>
          <h4 class="footer__title">{ch["footer_guides"]}</h4>
          <ul>
            <li><a href="/guides/bulk-order-guide.html">Bulk Order Guide</a></li>
            <li><a href="/guides/process-comparison.html">Process Comparison</a></li>
            <li><a href="/guides/faq.html">FAQ (27)</a></li>
            <li><a href="/blog/">Blog</a></li>
          </ul>
        </div>
      </div>
      <div class="footer__bottom">
        <span>{ch["footer_copy"]}</span>
        <span>Kunshan, Jiangsu · ISO 9001:2015 · BSCI · RoHS</span>
      </div>
    </div>
  </footer>

  <div class="float-cta">
    <a href="https://wa.me/8615711047494" class="is-wa" target="_blank" rel="noopener noreferrer" aria-label="WhatsApp">
      <svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.5 14.4c-.3-.2-1.7-.9-2-1-.3-.1-.4-.1-.6.2s-.7.9-.9 1.1c-.2.2-.3.2-.6.1s-1.2-.5-2.3-1.4c-.9-.8-1.4-1.7-1.6-2-.2-.3 0-.5.1-.6l.5-.5c.1-.2.2-.3.3-.5 0-.2 0-.4 0-.5 0-.2-.6-1.4-.8-1.9-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.5.1-.7.3-.3.2-1 1-1 2.4s1 2.8 1.2 3c.1.2 2 3.1 5 4.3.7.3 1.2.5 1.7.6.7.2 1.3.2 1.8.1.6-.1 1.7-.7 2-1.4.2-.7.2-1.3.2-1.4-.1-.2-.3-.2-.5-.3zM12 2C6.5 2 2 6.5 2 12c0 1.8.5 3.4 1.3 4.9L2 22l5.3-1.3c1.4.8 3 1.2 4.7 1.2 5.5 0 10-4.5 10-10S17.5 2 12 2z"/></svg>
    </a>
    <a href="mailto:sales@chinapinsfactory.com" aria-label="Email">
      <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2.5" y="4.5" width="19" height="15" rx="2"/><path d="M3 6l9 6.5L21 6"/></svg>
    </a>
  </div>

  <div class="mobile-bar">
    <div class="mobile-bar__row">
      <a href="https://wa.me/8615711047494" class="is-wa" target="_blank" rel="noopener noreferrer">WhatsApp</a>
      <a href="mailto:sales@chinapinsfactory.com">Email</a>
      <a href="{quote_href}" class="is-primary">{ch["mobile_quote"]}</a>
    </div>
  </div>

  <script src="/assets/js/main.js" defer></script>
</body>
</html>
"""


def main():
    # 1. Generate 12 DE/ES pages
    created = 0
    for lang, pages in PAGES.items():
        for rel_path, data in pages.items():
            assert len(data["title"]) <= 60, f"{lang}/{rel_path} title too long ({len(data['title'])})"
            out_path = ROOT / lang / rel_path
            out_path.parent.mkdir(parents=True, exist_ok=True)
            out_path.write_text(render_page(lang, rel_path, data), encoding="utf-8", newline="\n")
            created += 1
    print(f"[1] Generated {created} localized pages under /de/ and /es/")

    # 2. Inject language switcher + bidirectional hreflang on all 41 English pages
    en_updated = 0
    for f in sorted(ROOT.rglob("*.html")):
        rel = f.relative_to(ROOT).as_posix()
        if rel.startswith((".workbuddy", "node_modules", "scripts", "de/", "es/")):
            continue
        raw = f.read_bytes()
        eol = "\r\n" if b"\r\n" in raw else "\n"
        text = raw.decode("utf-8").replace("\r\n", "\n")
        orig = text

        is_paired = rel in PAIRED_REL_PATHS
        sw = render_lang_switch("en", rel, is_paired)

        # Replace or insert lang-switch right before <div class="header__cta">
        if '<div class="lang-switch"' in text:
            text = re.sub(r'<div class="lang-switch"[^>]*>.*?</div>', sw, text, count=1, flags=re.S)
        else:
            text = text.replace('      <div class="header__cta">', f'      {sw}\n\n      <div class="header__cta">', 1)

        # Update hreflang on the 6 paired English pages
        if is_paired:
            en_u = lang_url("en", rel)
            new_hl = render_hreflang_tags(rel)
            # Replace existing hreflang block (en + optional de/es + x-default)
            pat = re.compile(
                r'  <link rel="alternate" hreflang="en" href="' + re.escape(en_u) + r'">(?:\s*<link rel="alternate" hreflang="(?:de|es)"[^>]+>)*\s*<link rel="alternate" hreflang="x-default" href="' + re.escape(en_u) + r'">',
                re.S
            )
            if pat.search(text):
                text = pat.sub(new_hl, text, count=1)

        if text != orig:
            if eol == "\r\n":
                text = text.replace("\n", "\r\n")
            f.write_bytes(text.encode("utf-8"))
            en_updated += 1
    print(f"[2] Updated language switcher & hreflang on {en_updated} English pages")

    # 3. Sync sitemap.xml with all 12 new DE/ES URLs
    sm_path = ROOT / "sitemap.xml"
    sm_raw = sm_path.read_bytes()
    sm_eol = "\r\n" if b"\r\n" in sm_raw else "\n"
    sm = sm_raw.decode("utf-8").replace("\r\n", "\n")
    added_sm = 0
    additions = []
    for lang in ("de", "es"):
        for rel_path in PAIRED_REL_PATHS:
            u = lang_url(lang, rel_path)
            if f"<loc>{u}</loc>" not in sm:
                prio = "0.9" if rel_path == "index.html" else "0.8"
                additions.append(
                    f"  <url>\n"
                    f"    <loc>{u}</loc>\n"
                    f"    <lastmod>{TODAY}</lastmod>\n"
                    f"    <changefreq>monthly</changefreq>\n"
                    f"    <priority>{prio}</priority>\n"
                    f"  </url>"
                )
                added_sm += 1
    if additions:
        sm = sm.replace("</urlset>", "\n".join(additions) + "\n</urlset>")
        if sm_eol == "\r\n":
            sm = sm.replace("\n", "\r\n")
        sm_path.write_bytes(sm.encode("utf-8"))
    print(f"[3] Added {added_sm} localized URLs to sitemap.xml")

    # 4. Sync llms.txt with localized DE/ES landing pages
    llms_path = ROOT / "llms.txt"
    llms_raw = llms_path.read_bytes()
    llms_eol = "\r\n" if b"\r\n" in llms_raw else "\n"
    llms = llms_raw.decode("utf-8").replace("\r\n", "\n")
    if "## Multilingual landing pages" not in llms:
        block = """
## Multilingual landing pages (Deutsch / Español)

- [Deutsch — Startseite](https://www.chinapinsfactory.com/de/): Individuelle Anstecknadeln & Emaille-Pins direkt ab Fabrik in Kunshan, China.
- [Deutsch — Emaille-Pins](https://www.chinapinsfactory.com/de/products/custom-enamel-pins.html): Hartemaille, Weichemaille, Die Struck, 3D-Druckguss und Offsetdruck im Großhandel.
- [Deutsch — Metall- & Magnetabzeichen](https://www.chinapinsfactory.com/de/products/custom-metal-badges.html): Metallabzeichen und magnetische Namensschilder mit Gravur und Seriennummern.
- [Deutsch — Challenge Coins & Medaillen](https://www.chinapinsfactory.com/de/products/custom-metal-swag.html): Schwere Sonderprägungen, Sportmedaillen und Schlüsselanhänger.
- [Deutsch — Unsere Fabrik](https://www.chinapinsfactory.com/de/company/factory.html): 8.000 m² Werk in Kunshan, ISO 9001:2015, BSCI, EU REACH & RoHS.
- [Deutsch — Angebot anfordern](https://www.chinapinsfactory.com/de/products/request-a-quote.html): Werksangebot und kostenloser 2D/3D-CAD-Entwurf in 12 Stunden.
- [Español — Inicio](https://www.chinapinsfactory.com/es/): Pines personalizados al por mayor directo de fábrica en Kunshan, China.
- [Español — Pines esmaltados](https://www.chinapinsfactory.com/es/products/custom-enamel-pins.html): Esmalte duro, esmalte blando, die struck, fundición 3D e impresión offset.
- [Español — Insignias metálicas y con imán](https://www.chinapinsfactory.com/es/products/custom-metal-badges.html): Gafetes magnéticos, escudos e insignias metálicas personalizadas.
- [Español — Monedas y medallas](https://www.chinapinsfactory.com/es/products/custom-metal-swag.html): Challenge coins de 3–4 mm, medallas deportivas y llaveros metálicos.
- [Español — Nuestra fábrica](https://www.chinapinsfactory.com/es/company/factory.html): Planta propia de 8,000 m², ISO 9001:2015, BSCI, RoHS y REACH.
- [Español — Solicitar cotización](https://www.chinapinsfactory.com/es/products/request-a-quote.html): Cotización directa de fábrica y prueba CAD 2D/3D gratis en 12 horas.
"""
        llms = llms.rstrip() + "\n" + block
        if llms_eol == "\r\n":
            llms = llms.replace("\n", "\r\n")
        llms_path.write_bytes(llms.encode("utf-8"))
        print("[4] Added DE/ES section to llms.txt")


if __name__ == "__main__":
    main()
