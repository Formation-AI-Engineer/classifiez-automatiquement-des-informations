"""
Génération d'une variante moderne de la présentation HR Analytics.

- Repart d'une présentation vierge 16:9 (sans le template historique).
- Charte épurée : navy + teal + corail, beaucoup d'espace, typographie marquée.
- Réutilise les graphiques générés par generate_slides.py.
- Sortie : CAMARA_Lamine_presentation_HR_Analytics_modern.pptx
"""

from __future__ import annotations

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

from generate_slides import generate_all_charts

OUTPUT_PPTX = "CAMARA_Lamine_presentation_HR_Analytics_modern.pptx"

# ---------------------------------------------------------------------------
# Charte moderne
# ---------------------------------------------------------------------------

NAVY = RGBColor(0x0F, 0x17, 0x2A)         # slate-900
NAVY_SOFT = RGBColor(0x1E, 0x29, 0x3B)    # slate-800
SLATE = RGBColor(0x47, 0x55, 0x69)        # slate-600
SLATE_LIGHT = RGBColor(0x94, 0xA3, 0xB8)  # slate-400
BG = RGBColor(0xF8, 0xFA, 0xFC)           # slate-50
CARD = RGBColor(0xFF, 0xFF, 0xFF)
LINE = RGBColor(0xE2, 0xE8, 0xF0)         # slate-200

TEAL = RGBColor(0x14, 0xB8, 0xA6)         # teal-500
TEAL_DARK = RGBColor(0x0D, 0x94, 0x88)
CORAL = RGBColor(0xF4, 0x3F, 0x5E)        # rose-500
AMBER = RGBColor(0xF5, 0x9E, 0x0B)        # amber-500
EMERALD = RGBColor(0x10, 0xB9, 0x81)      # emerald-500
INDIGO = RGBColor(0x63, 0x66, 0xF1)       # indigo-500

WHITE = RGBColor(0xFF, 0xFF, 0xFF)

FONT = "Calibri"

# Slide 16:9 widescreen
SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)

# Marges
M_LEFT = Inches(0.7)
M_RIGHT = Inches(0.7)
SIDEBAR_W = Inches(0.18)


# ---------------------------------------------------------------------------
# Helpers (sans transformation, coordonnées directes)
# ---------------------------------------------------------------------------


def add_rect(slide, left, top, width, height, fill, line=None, line_width=None):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill
    if line is None:
        shape.line.fill.background()
    else:
        shape.line.color.rgb = line
        if line_width is not None:
            shape.line.width = line_width
    shape.shadow.inherit = False
    return shape


def add_text(slide, left, top, width, height, text, *, size=12, bold=False,
             color=NAVY, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, font=FONT):
    box = slide.shapes.add_textbox(left, top, width, height)
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = 0
    tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    p = tf.paragraphs[0]
    p.text = text
    p.alignment = align
    run = p.runs[0]
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    run.font.name = font
    return box


def add_bullets(slide, left, top, width, height, items, *, size=12,
                color=NAVY, accent=TEAL, spacing=Pt(4)):
    box = slide.shapes.add_textbox(left, top, width, height)
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = 0
    tf.margin_top = tf.margin_bottom = 0
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = spacing
        # bullet en couleur d'accent
        run = p.add_run()
        run.text = "▍ "
        run.font.size = Pt(size)
        run.font.color.rgb = accent
        run.font.bold = True
        run.font.name = FONT
        run2 = p.add_run()
        run2.text = item
        run2.font.size = Pt(size)
        run2.font.color.rgb = color
        run2.font.name = FONT
    return box


def add_picture(slide, path, left, top, width, height):
    return slide.shapes.add_picture(path, left, top, width=width, height=height)


def add_circle(slide, left, top, size, fill, line=None):
    shape = slide.shapes.add_shape(MSO_SHAPE.OVAL, left, top, size, size)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill
    if line is None:
        shape.line.fill.background()
    else:
        shape.line.color.rgb = line
    shape.shadow.inherit = False
    return shape


def add_icon_badge(slide, left, top, size, color, glyph, *,
                   glyph_color=WHITE, glyph_size=None):
    """Pastille ronde colorée avec un glyphe unicode centré (icône simple)."""
    add_circle(slide, left, top, size, color)
    if glyph_size is None:
        glyph_size = int(size / Inches(1) * 18)
    box = slide.shapes.add_textbox(left, top, size, size)
    tf = box.text_frame
    tf.margin_left = tf.margin_right = 0
    tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    run = p.add_run()
    run.text = glyph
    run.font.size = Pt(glyph_size)
    run.font.bold = True
    run.font.color.rgb = glyph_color
    run.font.name = "Segoe UI Symbol"
    return box


def add_stepper(slide, left, top, width, steps, *, color=TEAL):
    """Frise horizontale : cercles numérotés reliés par un trait."""
    n = len(steps)
    badge = Inches(0.55)
    line_y = top + badge / 2
    # Trait reliant les badges
    add_rect(slide, left + badge / 2, line_y - Inches(0.02),
             width - badge, Inches(0.04), LINE)
    for i, label in enumerate(steps):
        cx = left + int((width - badge) * i / max(n - 1, 1))
        add_circle(slide, cx, top, badge, color)
        # Numéro
        b = slide.shapes.add_textbox(cx, top, badge, badge)
        tf = b.text_frame
        tf.margin_left = tf.margin_right = 0
        tf.margin_top = tf.margin_bottom = 0
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = f"{i + 1}"
        r.font.size = Pt(16)
        r.font.bold = True
        r.font.color.rgb = WHITE
        r.font.name = FONT
        # Label sous le badge
        add_text(slide, cx - Inches(1.0), top + badge + Inches(0.1),
                 Inches(2.0) + badge, Inches(0.4), label,
                 size=10, bold=True, color=NAVY, align=PP_ALIGN.CENTER)


def add_hbar_chart(slide, left, top, width, items, *, row_h=Inches(0.45),
                   gap=Inches(0.12), max_value=None):
    """Mini histogramme horizontal natif (rectangles colorés).

    items : liste de tuples (label, value, color).
    """
    if max_value is None:
        max_value = max(v for _, v, _ in items)
    label_w = Inches(2.4)
    value_w = Inches(0.7)
    bar_w = width - label_w - value_w - Inches(0.2)
    for i, (label, value, color) in enumerate(items):
        y = top + i * (row_h + gap)
        add_text(slide, left, y + Inches(0.05), label_w - Inches(0.1),
                 row_h, label, size=11, bold=True, color=NAVY)
        # Track gris
        add_rect(slide, left + label_w, y + Inches(0.12), bar_w,
                 Inches(0.22), LINE)
        # Barre colorée proportionnelle
        bw = int(bar_w * value / max_value)
        add_rect(slide, left + label_w, y + Inches(0.12), bw,
                 Inches(0.22), color)
        # Valeur à droite
        add_text(slide, left + label_w + bar_w + Inches(0.1),
                 y + Inches(0.05), value_w, row_h,
                 f"{value}", size=11, bold=True, color=color)


def add_table(slide, left, top, width, rows_data, *, header_color=NAVY,
              size=10, row_h=Inches(0.36)):
    rows = len(rows_data)
    cols = len(rows_data[0])
    height = row_h * rows
    table = slide.shapes.add_table(rows, cols, left, top, width, height).table
    for r, row in enumerate(rows_data):
        for c, val in enumerate(row):
            cell = table.cell(r, c)
            cell.text = str(val)
            cell.margin_left = cell.margin_right = Inches(0.08)
            cell.margin_top = cell.margin_bottom = Inches(0.04)
            for p in cell.text_frame.paragraphs:
                for run in p.runs:
                    run.font.size = Pt(size)
                    run.font.name = FONT
                    if r == 0:
                        run.font.bold = True
                        run.font.color.rgb = WHITE
                    else:
                        run.font.color.rgb = NAVY
            cell.fill.solid()
            if r == 0:
                cell.fill.fore_color.rgb = header_color
            else:
                cell.fill.fore_color.rgb = CARD if r % 2 == 1 else BG
    return table


# ---------------------------------------------------------------------------
# Décoration commune (background, sidebar, footer)
# ---------------------------------------------------------------------------


def decorate(slide, page_num: int, total: int, section: str | None = None):
    # Fond blanc cassé
    add_rect(slide, 0, 0, SLIDE_W, SLIDE_H, BG)
    # Sidebar gauche colorée (accent vertical)
    add_rect(slide, 0, 0, SIDEBAR_W, SLIDE_H, NAVY)
    add_rect(slide, 0, 0, SIDEBAR_W, Inches(1.2), TEAL)
    # Footer
    footer_y = Inches(7.05)
    add_rect(slide, M_LEFT, footer_y, SLIDE_W - M_LEFT - M_RIGHT, Pt(0.5), LINE)
    add_text(slide, M_LEFT, footer_y + Inches(0.08), Inches(6), Inches(0.3),
             "HR Analytics  ·  TechNova Partners", size=9, color=SLATE_LIGHT)
    add_text(slide, SLIDE_W - M_RIGHT - Inches(2), footer_y + Inches(0.08),
             Inches(2), Inches(0.3),
             f"{page_num:02d} / {total:02d}", size=9, color=SLATE,
             align=PP_ALIGN.RIGHT)
    if section:
        add_text(slide, SLIDE_W / 2 - Inches(3), footer_y + Inches(0.08),
                 Inches(6), Inches(0.3), section, size=9,
                 color=SLATE_LIGHT, align=PP_ALIGN.CENTER)


def add_header(slide, eyebrow: str, title: str, glyph: str = "■",
               icon_color=TEAL):
    """En-tête : icône + petit label + grand titre + filet."""
    top = Inches(0.55)
    badge = Inches(0.7)
    add_icon_badge(slide, M_LEFT, top, badge, icon_color, glyph)
    text_x = M_LEFT + badge + Inches(0.25)
    add_text(slide, text_x, top + Inches(0.02), Inches(10), Inches(0.3),
             eyebrow.upper(), size=11, bold=True, color=icon_color)
    add_text(slide, text_x, top + Inches(0.3), Inches(12), Inches(0.7),
             title, size=26, bold=True, color=NAVY)
    add_rect(slide, M_LEFT, top + Inches(1.1), Inches(0.6), Inches(0.05),
             icon_color)


# ---------------------------------------------------------------------------
# Construction des slides
# ---------------------------------------------------------------------------


def build_presentation(charts: dict) -> Presentation:
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H
    blank = prs.slide_layouts[6]  # blank layout

    TOTAL = 12

    # ============= Slide 1 — Cover =============
    slide = prs.slides.add_slide(blank)
    # Fond split : gauche navy, droite blanc
    add_rect(slide, 0, 0, SLIDE_W, SLIDE_H, BG)
    add_rect(slide, 0, 0, Inches(5.2), SLIDE_H, NAVY)
    add_rect(slide, Inches(5.2), 0, Inches(0.06), SLIDE_H, TEAL)
    # Bloc gauche : éléments d'identité
    add_text(slide, Inches(0.6), Inches(0.7), Inches(4), Inches(0.3),
             "HR ANALYTICS", size=11, bold=True, color=TEAL)
    add_text(slide, Inches(0.6), Inches(6.6), Inches(4.4), Inches(0.3),
             "TechNova Partners", size=12, bold=True, color=WHITE)
    add_text(slide, Inches(0.6), Inches(6.85), Inches(4.4), Inches(0.3),
             "Lamine CAMARA   ·   Mars 2026", size=10, color=SLATE_LIGHT)

    # Bloc droite : titre et sous-titre
    add_text(slide, Inches(5.7), Inches(2.4), Inches(7.2), Inches(0.4),
             "PROJET DE CLASSIFICATION", size=12, bold=True, color=TEAL)
    add_text(slide, Inches(5.7), Inches(2.8), Inches(7.5), Inches(1.6),
             "Classifiez automatiquement\ndes informations",
             size=40, bold=True, color=NAVY)
    add_rect(slide, Inches(5.7), Inches(4.95), Inches(0.7), Inches(0.06), CORAL)
    add_text(slide, Inches(5.7), Inches(5.1), Inches(7.5), Inches(0.7),
             "Identifiez les causes d'attrition au sein d'une ESN",
             size=18, color=SLATE)

    # ============= Slide 2 — Les données =============
    slide = prs.slides.add_slide(blank)
    decorate(slide, 2, TOTAL, "Contexte")
    add_header(slide, "01 — Contexte", "Les données", glyph="◉",
               icon_color=TEAL)

    # KPIs
    kpis = [
        ("1 470", "Employés analysés", TEAL),
        ("3", "Sources de données", INDIGO),
        ("34", "Variables initiales", AMBER),
        ("16,1 %", "Taux de départ", CORAL),
    ]
    kpi_w = Inches(2.85)
    for i, (val, lbl, color) in enumerate(kpis):
        x = M_LEFT + Inches(i * 3.0)
        add_rect(slide, x, Inches(2.0), kpi_w, Inches(1.25), CARD, line=LINE)
        add_rect(slide, x, Inches(2.0), Inches(0.08), Inches(1.25), color)
        add_text(slide, x + Inches(0.25), Inches(2.15), kpi_w - Inches(0.4),
                 Inches(0.7), val, size=28, bold=True, color=NAVY)
        add_text(slide, x + Inches(0.25), Inches(2.78), kpi_w - Inches(0.4),
                 Inches(0.4), lbl, size=11, color=SLATE)

    # Tableau sources
    add_text(slide, M_LEFT, Inches(3.7), Inches(6), Inches(0.3),
             "SOURCES", size=10, bold=True, color=TEAL)
    add_table(slide, M_LEFT, Inches(4.05), Inches(7.5), [
        ["Fichier", "Contenu", "Lignes", "Cols"],
        ["extrait_sirh.csv", "Données administratives (âge, salaire, poste…)", "1 470", "12"],
        ["extrait_eval.csv", "Satisfaction, évaluations, heures sup.", "1 470", "10"],
        ["extrait_sondage.csv", "Variable cible, distance, formation…", "1 470", "12"],
    ], size=10)

    # Graphique cible
    add_text(slide, Inches(8.6), Inches(3.7), Inches(4), Inches(0.3),
             "RÉPARTITION CIBLE", size=10, bold=True, color=TEAL)
    add_picture(slide, charts["target"], Inches(8.5), Inches(4.0),
                width=Inches(4.2), height=Inches(2.5))

    # Note bas
    add_bullets(slide, M_LEFT, Inches(6.0), Inches(7.5), Inches(1.0), [
        "Clé commune : identifiant employé (formats normalisés entre les 3 sources)",
        "Jointure interne — aucune perte de ligne, 0 valeur manquante, 0 doublon",
        "3 colonnes constantes exclues",
    ], size=10, color=SLATE)

    # ============= Slide 3 — Préparation =============
    slide = prs.slides.add_slide(blank)
    decorate(slide, 3, TOTAL, "Préparation")
    add_header(slide, "02 — Préparation", "Préparation des données",
               glyph="⚙", icon_color=INDIGO)

    # Stepper horizontal — pipeline de préparation (aligné sur les 3 blocs)
    add_stepper(slide, M_LEFT + Inches(1.5), Inches(2.0), Inches(9.0),
                ["Nettoyage", "Feature engineering", "Encodage & split"],
                color=INDIGO)

    cols = [
        ("Nettoyage", TEAL, [
            "Normalisation des clés de jointure entre les 3 fichiers",
            "Conversion du % d'augmentation (texte → flottant)",
            "Suppression de 3 colonnes constantes",
            "Outliers conservés (valeurs cohérentes)",
        ]),
        ("Feature engineering", INDIGO, [
            "ratio_anciennete_experience",
            "satisfaction_moyenne (échelle 1-4)",
            "ecart_evaluation",
            "anciennete_sans_promotion",
            "4 variables supprimées (multicolinéarité r > 0,75)",
        ]),
        ("Encodage et split", AMBER, [
            "Variables binaires : mapping 0/1",
            "Variables ordinales : mapping ordonné",
            "Variables nominales : OneHotEncoding",
            "Dataset final : 1 470 × 40 features",
            "Split 80/20 stratifié",
        ]),
    ]
    col_w = Inches(3.95)
    cols_top = Inches(3.2)
    for i, (titre, color, items) in enumerate(cols):
        x = M_LEFT + Inches(i * 4.05)
        add_rect(slide, x, cols_top, col_w, Inches(3.6), CARD, line=LINE)
        add_rect(slide, x, cols_top, col_w, Inches(0.08), color)
        add_text(slide, x + Inches(0.25), cols_top + Inches(0.2),
                 col_w - Inches(0.4), Inches(0.4),
                 f"0{i+1}", size=11, bold=True, color=color)
        add_text(slide, x + Inches(0.25), cols_top + Inches(0.45),
                 col_w - Inches(0.4), Inches(0.5),
                 titre, size=16, bold=True, color=NAVY)
        add_bullets(slide, x + Inches(0.25), cols_top + Inches(1.0),
                    col_w - Inches(0.5), Inches(2.5),
                    items, size=10, color=SLATE, accent=color)

    # ============= Slide 4 — EDA 1 =============
    slide = prs.slides.add_slide(blank)
    decorate(slide, 4, TOTAL, "Analyse exploratoire")
    add_header(slide, "03 — Insights", "Facteurs clés (1/2)",
               glyph="◈", icon_color=CORAL)

    insights1 = [
        ("Heures supplémentaires : facteur n°1", CORAL, [
            "30,5 % de départs chez les employés faisant des heures sup.",
            "vs 10,4 % sans heures sup.",
            "Risque multiplié par 3",
        ]),
        ("Démissionnaires : ~30 % de revenu en moins", INDIGO, [
            "Revenu moyen : 4 787 € (Oui) vs 6 833 € (Non)",
            "Médiane : 3 202 € vs 5 204 €",
            "Bas salaire + heures sup. = cocktail à risque",
        ]),
    ]
    for i, (titre, color, items) in enumerate(insights1):
        y = Inches(2.0 + i * 2.45)
        add_rect(slide, M_LEFT, y, Inches(6.5), Inches(2.25), CARD, line=LINE)
        add_rect(slide, M_LEFT, y, Inches(0.1), Inches(2.25), color)
        add_text(slide, M_LEFT + Inches(0.3), y + Inches(0.18),
                 Inches(6.0), Inches(0.4), titre, size=14, bold=True, color=NAVY)
        add_bullets(slide, M_LEFT + Inches(0.3), y + Inches(0.65),
                    Inches(6.0), Inches(1.5), items, size=11, color=SLATE,
                    accent=color)

    add_picture(slide, charts["overtime"], Inches(7.7), Inches(2.0),
                width=Inches(5.0), height=Inches(2.2))
    add_picture(slide, charts["revenue"], Inches(7.7), Inches(4.45),
                width=Inches(5.0), height=Inches(2.2))

    # ============= Slide 5 — EDA 2 =============
    slide = prs.slides.add_slide(blank)
    decorate(slide, 5, TOTAL, "Analyse exploratoire")
    add_header(slide, "03 — Insights", "Facteurs clés (2/2)",
               glyph="◈", icon_color=EMERALD)

    insights2 = [
        ("Les jeunes employés sont les plus vulnérables", EMERALD, [
            "Âge moyen : 33,6 ans vs 37,6 ans",
            "Ancienneté médiane : 3 ans (Oui) vs 6 ans (Non)",
            "Profil : jeune, peu d'ancienneté, bas niveau hiérarchique",
        ]),
        ("Les célibataires partent 2 fois plus", AMBER, [
            "Taux : 25,5 % (célibataires) vs 12,5 % (mariés)",
            "Déplacements fréquents : 24,9 % vs 8,0 %",
            "Commercial (20,6 %) et RH (19,0 %) les plus touchés",
        ]),
    ]
    for i, (titre, color, items) in enumerate(insights2):
        y = Inches(2.0 + i * 2.15)
        add_rect(slide, M_LEFT, y, Inches(6.5), Inches(1.95), CARD, line=LINE)
        add_rect(slide, M_LEFT, y, Inches(0.1), Inches(1.95), color)
        add_text(slide, M_LEFT + Inches(0.3), y + Inches(0.15),
                 Inches(6.0), Inches(0.4), titre, size=14, bold=True, color=NAVY)
        add_bullets(slide, M_LEFT + Inches(0.3), y + Inches(0.6),
                    Inches(6.0), Inches(1.3), items, size=11, color=SLATE,
                    accent=color)

    add_picture(slide, charts["age"], Inches(7.7), Inches(2.0),
                width=Inches(5.0), height=Inches(3.3))

    # Bandeau profil type
    add_rect(slide, M_LEFT, Inches(6.4), SLIDE_W - M_LEFT - M_RIGHT,
             Inches(0.55), NAVY)
    add_text(slide, M_LEFT + Inches(0.25), Inches(6.5), Inches(11), Inches(0.4),
             "PROFIL TYPE  ·  jeune (~32 ans), célibataire, faible ancienneté, bas salaire, "
             "fait des heures sup., ne participe pas au PEE",
             size=11, bold=True, color=WHITE)

    # ============= Slide 6 — Méthodologie =============
    slide = prs.slides.add_slide(blank)
    decorate(slide, 6, TOTAL, "Modélisation")
    add_header(slide, "04 — Modélisation", "Méthodologie de modélisation",
               glyph="⚛", icon_color=INDIGO)

    # Stepper horizontal — pipeline de modélisation
    add_stepper(slide, M_LEFT + Inches(1.5), Inches(2.0), Inches(9.0),
                ["Approche", "Modèles testés", "Validation & tuning"],
                color=INDIGO)

    methodo = [
        ("Approche", TEAL, [
            "Classification binaire (départ Oui/Non)",
            "Classes déséquilibrées (16 % / 84 %)",
            "Métrique prioritaire : recall",
            "Manquer un départ coûte plus cher qu'une fausse alerte",
        ]),
        ("Modèles testés", INDIGO, [
            "Baseline : DummyClassifier",
            "Linéaire : LogisticRegression",
            "Non-linéaires : RandomForest, XGBoost, CatBoost",
            "Gestion déséquilibre : class_weight, scale_pos_weight",
            "SMOTE, undersampling, SMOTETomek",
            "Retenu : CatBoost",
        ]),
        ("Validation et tuning", AMBER, [
            "Split 80/20 stratifié",
            "Cross-validation 5 folds",
            "Optimisation du seuil (≈ 0,50)",
            "RandomizedSearchCV (100 combi., 5 folds)",
            "Métriques : recall, précision, F1, AUC-PR",
        ]),
    ]
    col_w = Inches(3.95)
    methodo_top = Inches(3.2)
    for i, (titre, color, items) in enumerate(methodo):
        x = M_LEFT + Inches(i * 4.05)
        add_rect(slide, x, methodo_top, col_w, Inches(3.6), CARD, line=LINE)
        add_rect(slide, x, methodo_top, col_w, Inches(0.08), color)
        add_text(slide, x + Inches(0.25), methodo_top + Inches(0.2),
                 col_w - Inches(0.4), Inches(0.4),
                 f"0{i+1}", size=11, bold=True, color=color)
        add_text(slide, x + Inches(0.25), methodo_top + Inches(0.45),
                 col_w - Inches(0.4), Inches(0.5),
                 titre, size=16, bold=True, color=NAVY)
        add_bullets(slide, x + Inches(0.25), methodo_top + Inches(1.0),
                    col_w - Inches(0.5), Inches(2.5),
                    items, size=10, color=SLATE, accent=color)

    # ============= Slide 7 — Performance =============
    slide = prs.slides.add_slide(blank)
    decorate(slide, 7, TOTAL, "Performance")
    add_header(slide, "05 — Performance", "Performance du modèle CatBoost",
               glyph="✓", icon_color=EMERALD)

    perf = [
        ("55,3 %", "Recall", "départs détectés", CORAL),
        ("57,8 %", "Précision", "vrais positifs", INDIGO),
        ("0,57", "F1-score", "classe départ", TEAL),
        ("0,60", "AUC-PR", "qualité globale", AMBER),
    ]
    kw = Inches(2.85)
    for i, (val, lbl, sub, color) in enumerate(perf):
        x = M_LEFT + Inches(i * 3.0)
        add_rect(slide, x, Inches(2.0), kw, Inches(1.4), CARD, line=LINE)
        add_rect(slide, x, Inches(2.0), Inches(0.08), Inches(1.4), color)
        add_text(slide, x + Inches(0.25), Inches(2.1), kw - Inches(0.4),
                 Inches(0.7), val, size=30, bold=True, color=NAVY)
        add_text(slide, x + Inches(0.25), Inches(2.78), kw - Inches(0.4),
                 Inches(0.3), lbl, size=11, bold=True, color=color)
        add_text(slide, x + Inches(0.25), Inches(3.02), kw - Inches(0.4),
                 Inches(0.3), sub, size=9, color=SLATE)

    add_text(slide, M_LEFT, Inches(3.8), Inches(7), Inches(0.3),
             "COMPARAISON DES MODÈLES", size=10, bold=True, color=TEAL)
    add_table(slide, M_LEFT, Inches(4.15), Inches(7.5), [
        ["Modèle", "Recall", "Précision", "F1"],
        ["DummyClassifier", "0,00", "0,00", "0,00"],
        ["LogisticRegression", "0,34", "0,64", "0,44"],
        ["RandomForest", "0,15", "0,54", "0,23"],
        ["CatBoost (retenu)", "0,55", "0,58", "0,57"],
        ["CatBoost (tuné)", "0,68", "0,41", "0,51"],
    ], size=10)

    add_text(slide, Inches(8.6), Inches(3.8), Inches(4), Inches(0.3),
             "MATRICE DE CONFUSION", size=10, bold=True, color=TEAL)
    add_picture(slide, charts["confusion"], Inches(8.5), Inches(4.1),
                width=Inches(4.2), height=Inches(2.7))

    # ============= Slide 8 — Top facteurs =============
    slide = prs.slides.add_slide(blank)
    decorate(slide, 8, TOTAL, "Facteurs")
    add_header(slide, "06 — Causes", "Causes de départ — facteurs influents",
               glyph="⚑", icon_color=CORAL)

    add_picture(slide, charts["features"], M_LEFT, Inches(2.0),
                width=Inches(7.0), height=Inches(3.3))

    # Mini histogramme natif — risque relatif (multiplicateur)
    add_text(slide, M_LEFT, Inches(5.45), Inches(7.0), Inches(0.3),
             "RISQUE RELATIF DE DÉPART (×)", size=10, bold=True, color=TEAL)
    add_hbar_chart(slide, M_LEFT, Inches(5.75), Inches(7.0), [
        ("Heures sup.", 3.0, CORAL),
        ("Pas de PEE", 2.1, INDIGO),
        ("Bas salaire", 1.7, AMBER),
        ("Célibataire", 2.0, EMERALD),
    ], row_h=Inches(0.2), gap=Inches(0.05))

    facteurs = [
        ("01", "Heures supplémentaires", "Risque × 3 (30,5 % vs 10,4 %)", CORAL),
        ("02", "Participation au PEE", "Marqueur fort de désengagement", INDIGO),
        ("03", "Revenu mensuel", "< 3 000 € : population à risque", AMBER),
        ("04", "Ancienneté sans promotion", "Sentiment de stagnation", EMERALD),
        ("05", "Satisfaction moyenne", "Seuil critique : 2,5 / 4", TEAL),
        ("06", "Âge", "Transition autour de 33-35 ans", SLATE),
    ]
    for i, (rank, titre, desc, color) in enumerate(facteurs):
        y = Inches(2.0 + i * 0.78)
        add_rect(slide, Inches(8.0), y, Inches(4.7), Inches(0.7), CARD, line=LINE)
        add_text(slide, Inches(8.1), y + Inches(0.13), Inches(0.6),
                 Inches(0.4), rank, size=14, bold=True, color=color)
        add_text(slide, Inches(8.7), y + Inches(0.08), Inches(4.0),
                 Inches(0.32), titre, size=11, bold=True, color=NAVY)
        add_text(slide, Inches(8.7), y + Inches(0.36), Inches(4.0),
                 Inches(0.3), desc, size=9, color=SLATE)

    # ============= Slide 9 — Direction des effets =============
    slide = prs.slides.add_slide(blank)
    decorate(slide, 9, TOTAL, "SHAP")
    add_header(slide, "07 — Interprétabilité",
               "Direction des effets — analyse SHAP",
               glyph="⇄", icon_color=AMBER)

    add_table(slide, M_LEFT, Inches(2.0), SLIDE_W - M_LEFT - M_RIGHT, [
        ["Facteur", "Situation à risque", "Effet départ", "Situation protectrice", "Effet rétention"],
        ["Heures supplémentaires", "Fait des heures sup.", "Très fort (+0,45)", "Pas d'heures sup.", "Fort (-0,30)"],
        ["Participation PEE", "0 participation", "Fort (+0,25)", "≥ 1 participation", "Fort (-0,20 à -0,35)"],
        ["Revenu mensuel", "< 3 000 €/mois", "Modéré à fort", "> 7 000 €/mois", "Modéré (négatif)"],
        ["Satisfaction moyenne", "Score < 2,5 / 4", "Fort (+0,25)", "Score > 3,0 / 4", "Modéré (négatif)"],
        ["Âge", "< 33 ans", "Modéré (+0,10 à +0,22)", "> 35 ans", "Modéré (négatif)"],
        ["Ancienneté sans promo", "0-2 ans", "Modéré (positif)", "> 5 ans", "Modéré (négatif)"],
    ], size=11, row_h=Inches(0.42))

    y = Inches(5.6)
    add_rect(slide, M_LEFT, y, SLIDE_W - M_LEFT - M_RIGHT, Inches(1.3),
             CARD, line=LINE)
    add_rect(slide, M_LEFT, y, Inches(0.1), Inches(1.3), AMBER)
    add_text(slide, M_LEFT + Inches(0.25), y + Inches(0.12),
             Inches(11), Inches(0.35), "LECTURE CLÉ POUR LES RH",
             size=11, bold=True, color=AMBER)
    add_bullets(slide, M_LEFT + Inches(0.25), y + Inches(0.45),
                Inches(11.5), Inches(0.85), [
                    "Supprimer les heures sup. divise le risque de départ par 3",
                    "Le PEE agit comme un ancrage : les employés investis sont nettement plus fidèles",
                    "Cumul bas salaire + heures sup. + pas de PEE = cocktail le plus explosif",
                ], size=10, color=SLATE, accent=AMBER)

    # ============= Slide 10 — Exemples individuels =============
    slide = prs.slides.add_slide(blank)
    decorate(slide, 10, TOTAL, "Cas individuels")
    add_header(slide, "08 — Exemples", "Exemples individuels — SHAP locales",
               glyph="◆", icon_color=INDIGO)

    exemples = [
        ("Vrai positif — départ détecté", CORAL,
         "Heures sup. (+0,86), pas de PEE (+0,29), peu d'expérience (+0,23). "
         "Le modèle identifie un cumul de facteurs cohérent avec le départ observé."),
        ("Vrai négatif — maintien détecté", EMERALD,
         "Pas d'heures sup. (−0,30), bon revenu (−0,25), participe au PEE (−0,24). "
         "Tous les facteurs protecteurs sont réunis."),
        ("Faux positif — fausse alerte", AMBER,
         "Heures sup. (+0,31), faible revenu (+0,28), déplacements (+0,28), pas de PEE (+0,28). "
         "L'employé est resté ; un entretien préventif aurait été utile."),
        ("Faux négatif — départ manqué", INDIGO,
         "Heures sup. (+0,43) compensées par PEE (−0,32), satisfaction (−0,25), revenu (−0,21). "
         "Départ probablement lié à des facteurs non mesurés."),
    ]
    cw = Inches(5.95)
    ch = Inches(2.25)
    for i, (titre, color, desc) in enumerate(exemples):
        x = M_LEFT + Inches((i % 2) * 6.05)
        y = Inches(2.0 + (i // 2) * 2.4)
        add_rect(slide, x, y, cw, ch, CARD, line=LINE)
        add_rect(slide, x, y, cw, Inches(0.08), color)
        add_text(slide, x + Inches(0.25), y + Inches(0.2), cw - Inches(0.5),
                 Inches(0.4), titre, size=13, bold=True, color=color)
        add_text(slide, x + Inches(0.25), y + Inches(0.65), cw - Inches(0.5),
                 Inches(1.5), desc, size=11, color=SLATE)

    # ============= Slide 11 — Recommandations =============
    slide = prs.slides.add_slide(blank)
    decorate(slide, 11, TOTAL, "Recommandations")
    add_header(slide, "09 — Recommandations",
               "Recommandations pour le département RH",
               glyph="★", icon_color=AMBER)

    recos = [
        ("01", "Surveiller et réduire les heures supplémentaires",
         "Suivi de la charge de travail et alertes au-delà d'un seuil. Levier le plus puissant.",
         CORAL, 5),
        ("02", "Promouvoir le Plan d'Épargne Entreprise (PEE)",
         "Encourager la participation dès l'onboarding. Ancrage financier et psychologique.",
         AMBER, 4),
        ("03", "Revaloriser les bas salaires",
         "Cibler les employés < 3 000 €, surtout ceux faisant des heures sup.",
         INDIGO, 4),
        ("04", "Accompagner les jeunes recrues (< 33 ans)",
         "Renforcer onboarding, suivi managérial et perspectives d'évolution.",
         EMERALD, 3),
        ("05", "Monitorer la satisfaction (seuil 2,5 / 4)",
         "Entretiens préventifs lorsque le score passe sous le seuil critique.",
         TEAL, 3),
    ]
    bar_track_w = Inches(2.6)
    for i, (rank, titre, desc, color, score) in enumerate(recos):
        y = Inches(2.0 + i * 0.95)
        add_rect(slide, M_LEFT, y, SLIDE_W - M_LEFT - M_RIGHT, Inches(0.85),
                 CARD, line=LINE)
        add_rect(slide, M_LEFT, y, Inches(0.1), Inches(0.85), color)
        add_text(slide, M_LEFT + Inches(0.3), y + Inches(0.18), Inches(0.7),
                 Inches(0.5), rank, size=18, bold=True, color=color)
        add_text(slide, M_LEFT + Inches(1.1), y + Inches(0.1), Inches(7.5),
                 Inches(0.35), titre, size=13, bold=True, color=NAVY)
        add_text(slide, M_LEFT + Inches(1.1), y + Inches(0.42), Inches(7.5),
                 Inches(0.35), desc, size=10, color=SLATE)
        # Mini histogramme natif d'impact (5 segments)
        bar_x = SLIDE_W - M_RIGHT - bar_track_w - Inches(0.1)
        add_text(slide, bar_x, y + Inches(0.08), bar_track_w, Inches(0.25),
                 "IMPACT", size=8, bold=True, color=SLATE_LIGHT)
        seg_w = (bar_track_w - Inches(0.2)) / 5
        for s in range(5):
            sx = bar_x + s * seg_w + Inches(0.04)
            fill = color if s < score else LINE
            add_rect(slide, sx, y + Inches(0.42), seg_w - Inches(0.06),
                     Inches(0.22), fill)

    # ============= Slide 12 — Limites & perspectives =============
    slide = prs.slides.add_slide(blank)
    decorate(slide, 12, TOTAL, "Limites & perspectives")
    add_header(slide, "10 — Conclusion", "Limites et perspectives",
               glyph="✦", icon_color=TEAL)

    # Carte limites
    add_rect(slide, M_LEFT, Inches(2.0), Inches(5.95), Inches(4.5),
             CARD, line=LINE)
    add_rect(slide, M_LEFT, Inches(2.0), Inches(5.95), Inches(0.08), CORAL)
    add_text(slide, M_LEFT + Inches(0.25), Inches(2.2), Inches(5.5),
             Inches(0.4), "LIMITES DU MODÈLE", size=11, bold=True, color=CORAL)
    add_text(slide, M_LEFT + Inches(0.25), Inches(2.5), Inches(5.5),
             Inches(0.5), "Là où le modèle reste perfectible",
             size=15, bold=True, color=NAVY)
    add_bullets(slide, M_LEFT + Inches(0.25), Inches(3.1), Inches(5.5),
                Inches(3.3), [
                    "Recall de 55 % : 45 % des départs encore manqués",
                    "19 fausses alertes / 45 : nécessite un filtre humain",
                    "Facteurs non mesurés (management, opportunités, vie privée)",
                    "Données statiques (pas de suivi longitudinal)",
                    "Déséquilibre des classes (16 % de départs)",
                ], size=11, color=SLATE, accent=CORAL)

    # Carte perspectives
    add_rect(slide, Inches(7.0), Inches(2.0), Inches(5.65), Inches(4.5),
             CARD, line=LINE)
    add_rect(slide, Inches(7.0), Inches(2.0), Inches(5.65), Inches(0.08), EMERALD)
    add_text(slide, Inches(7.25), Inches(2.2), Inches(5.2), Inches(0.4),
             "PERSPECTIVES", size=11, bold=True, color=EMERALD)
    add_text(slide, Inches(7.25), Inches(2.5), Inches(5.2), Inches(0.5),
             "Comment aller plus loin", size=15, bold=True, color=NAVY)
    add_bullets(slide, Inches(7.25), Inches(3.1), Inches(5.2), Inches(3.3), [
        "Enrichir les données (management, satisfaction client, résultats)",
        "Suivi longitudinal pour détecter les tendances",
        "Déployer en production : scoring mensuel",
        "Tableau de bord RH avec alertes",
        "Mesurer l'impact des actions correctives (A/B testing)",
    ], size=11, color=SLATE, accent=EMERALD)

    # Bandeau conclusion
    add_rect(slide, M_LEFT, Inches(6.55), SLIDE_W - M_LEFT - M_RIGHT,
             Inches(0.4), NAVY)
    add_text(slide, M_LEFT + Inches(0.25), Inches(6.62),
             Inches(12), Inches(0.3),
             "Un premier outil objectif et data-driven : combiné à l'expertise RH, "
             "il fait passer d'une approche réactive à une démarche préventive.",
             size=10, color=WHITE)

    return prs


def main() -> None:
    print("→ Génération des graphiques…")
    charts = generate_all_charts()
    print("→ Construction de la présentation moderne…")
    prs = build_presentation(charts)
    prs.save(OUTPUT_PPTX)
    print(f"✓ Présentation moderne générée : {OUTPUT_PPTX}")
    print(f"  Nombre de slides : {len(prs.slides)}")


if __name__ == "__main__":
    main()
