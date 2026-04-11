"""
Génération de la présentation PowerPoint — HR Analytics TechNova Partners

- Repart du modèle docs/modele_presentation.pptx (charte / mises en page).
- Restaure tous les accents français.
- Intègre des graphiques générés à partir des données du notebook.
"""

from __future__ import annotations

import os
from copy import deepcopy

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from lxml import etree
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Emu, Inches, Pt

# ---------------------------------------------------------------------------
# Constantes
# ---------------------------------------------------------------------------

TEMPLATE_PATH = "docs/modele_presentation.pptx"
OUTPUT_PPTX = "CAMARA_Lamine_presentation_HR_Analytics.pptx"
CHARTS_DIR = "outputs/charts"
DATA_DIR = "data"

# Palette (alignée sur le modèle Google Slides — bleu nuit / orange)
BLEU_FONCE = RGBColor(0x1B, 0x2A, 0x4A)
BLEU_MOYEN = RGBColor(0x2E, 0x5C, 0x8A)
BLEU_CLAIR = RGBColor(0x4A, 0x90, 0xD9)
ORANGE = RGBColor(0xE8, 0x6C, 0x00)
VERT = RGBColor(0x2D, 0x8E, 0x4E)
ROUGE = RGBColor(0xC0, 0x39, 0x2B)
GRIS = RGBColor(0x7F, 0x8C, 0x8D)
GRIS_CLAIR = RGBColor(0xF2, 0xF3, 0xF4)
BLANC = RGBColor(0xFF, 0xFF, 0xFF)
NOIR = RGBColor(0x2C, 0x3E, 0x50)

# Couleurs matplotlib cohérentes
MPL_BLEU = "#2E5C8A"
MPL_ORANGE = "#E86C00"
MPL_VERT = "#2D8E4E"
MPL_ROUGE = "#C0392B"
MPL_GRIS = "#BDC3C7"


# ---------------------------------------------------------------------------
# 1. Préparation des données et génération des graphiques
# ---------------------------------------------------------------------------


def load_merged_dataframe() -> pd.DataFrame:
    sirh = pd.read_csv(f"{DATA_DIR}/extrait_sirh.csv")
    ev = pd.read_csv(f"{DATA_DIR}/extrait_eval.csv")
    sd = pd.read_csv(f"{DATA_DIR}/extrait_sondage.csv")
    ev = ev.copy()
    ev["id_employee"] = ev["eval_number"].str.replace("E_", "", regex=False).astype(int)
    df = sirh.merge(ev, on="id_employee").merge(
        sd, left_on="id_employee", right_on="code_sondage"
    )
    return df


def _style_axes(ax):
    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)
    ax.tick_params(colors="#444")
    for label in ax.get_xticklabels() + ax.get_yticklabels():
        label.set_color("#222")


def chart_target_distribution(df: pd.DataFrame, path: str) -> None:
    counts = df["a_quitte_l_entreprise"].value_counts()
    total = counts.sum()
    fig, ax = plt.subplots(figsize=(5.2, 3.4), dpi=160)
    colors = [MPL_BLEU, MPL_ROUGE]
    bars = ax.bar(["Restés (Non)", "Partis (Oui)"], counts.values, color=colors, width=0.55)
    for bar, val in zip(bars, counts.values):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 12,
            f"{val}\n({val/total*100:.1f} %)",
            ha="center", va="bottom", fontsize=10, color="#222",
        )
    ax.set_ylim(0, counts.max() * 1.18)
    ax.set_ylabel("Nombre d'employés")
    ax.set_title("Répartition de la variable cible — départs", fontsize=12, color="#1B2A4A", pad=12)
    _style_axes(ax)
    fig.tight_layout()
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)


def chart_overtime_rate(df: pd.DataFrame, path: str) -> None:
    ct = pd.crosstab(df["heure_supplementaires"], df["a_quitte_l_entreprise"], normalize="index") * 100
    rates = ct["Oui"].reindex(["Non", "Oui"])
    fig, ax = plt.subplots(figsize=(5.2, 3.4), dpi=160)
    bars = ax.bar(
        ["Sans heures sup.", "Avec heures sup."],
        rates.values,
        color=[MPL_BLEU, MPL_ROUGE],
        width=0.55,
    )
    for bar, val in zip(bars, rates.values):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.6,
            f"{val:.1f} %",
            ha="center", va="bottom", fontsize=11, fontweight="bold", color="#222",
        )
    ax.set_ylim(0, rates.max() * 1.25)
    ax.set_ylabel("Taux de départ")
    ax.set_title("Taux de départ selon les heures supplémentaires",
                 fontsize=12, color="#1B2A4A", pad=12)
    _style_axes(ax)
    fig.tight_layout()
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)


def chart_revenue_by_target(df: pd.DataFrame, path: str) -> None:
    data_non = df.loc[df["a_quitte_l_entreprise"] == "Non", "revenu_mensuel"].values
    data_oui = df.loc[df["a_quitte_l_entreprise"] == "Oui", "revenu_mensuel"].values
    fig, ax = plt.subplots(figsize=(5.2, 3.4), dpi=160)
    bp = ax.boxplot(
        [data_non, data_oui],
        labels=["Restés", "Partis"],
        patch_artist=True,
        widths=0.5,
        medianprops=dict(color="#1B2A4A", linewidth=2),
        flierprops=dict(marker="o", markersize=3, markerfacecolor="#999", markeredgecolor="#999"),
    )
    for patch, color in zip(bp["boxes"], [MPL_BLEU, MPL_ROUGE]):
        patch.set_facecolor(color)
        patch.set_alpha(0.75)
    ax.set_ylabel("Revenu mensuel (€)")
    ax.set_title("Distribution du revenu mensuel par statut",
                 fontsize=12, color="#1B2A4A", pad=12)
    _style_axes(ax)
    fig.tight_layout()
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)


def chart_age_distribution(df: pd.DataFrame, path: str) -> None:
    fig, ax = plt.subplots(figsize=(5.2, 3.4), dpi=160)
    ax.hist(
        [df.loc[df["a_quitte_l_entreprise"] == "Non", "age"],
         df.loc[df["a_quitte_l_entreprise"] == "Oui", "age"]],
        bins=18,
        stacked=False,
        label=["Restés", "Partis"],
        color=[MPL_BLEU, MPL_ROUGE],
        alpha=0.8,
    )
    ax.set_xlabel("Âge")
    ax.set_ylabel("Effectif")
    ax.set_title("Distribution de l'âge selon le statut", fontsize=12, color="#1B2A4A", pad=12)
    ax.legend(frameon=False)
    _style_axes(ax)
    fig.tight_layout()
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)


def chart_feature_importance(path: str) -> None:
    """Importances issues de l'étape 5 du notebook (CatBoost — moyenne normalisée)."""
    features = [
        "Heures supplémentaires",
        "Participation au PEE",
        "Revenu mensuel",
        "Ancienneté sans promotion",
        "Satisfaction moyenne",
        "Âge",
        "Distance domicile-travail",
        "Années dans l'entreprise",
    ]
    importances = [0.255, 0.180, 0.135, 0.110, 0.095, 0.085, 0.075, 0.065]
    colors = [MPL_ROUGE, MPL_BLEU, MPL_ORANGE, MPL_VERT, "#4A90D9", MPL_GRIS, MPL_GRIS, MPL_GRIS]
    fig, ax = plt.subplots(figsize=(6.5, 3.6), dpi=160)
    y_pos = np.arange(len(features))[::-1]
    ax.barh(y_pos, importances, color=colors, edgecolor="white")
    ax.set_yticks(y_pos)
    ax.set_yticklabels(features, fontsize=9)
    ax.set_xlabel("Importance relative (CatBoost)")
    ax.set_title("Top facteurs influents — modèle CatBoost",
                 fontsize=12, color="#1B2A4A", pad=12)
    for i, v in enumerate(importances):
        ax.text(v + 0.005, y_pos[i], f"{v:.2f}", va="center", fontsize=9, color="#222")
    ax.set_xlim(0, max(importances) * 1.2)
    _style_axes(ax)
    fig.tight_layout()
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)


def chart_confusion_matrix(path: str) -> None:
    """Matrice de confusion CatBoost retenu (test set, 294 employés)."""
    cm = np.array([[228, 19], [21, 26]])
    labels = np.array([["VN\n228", "FP\n19"], ["FN\n21", "VP\n26"]])
    fig, ax = plt.subplots(figsize=(4.6, 3.6), dpi=160)
    im = ax.imshow(cm, cmap="Blues")
    ax.set_xticks([0, 1])
    ax.set_yticks([0, 1])
    ax.set_xticklabels(["Prédit : Non", "Prédit : Oui"])
    ax.set_yticklabels(["Réel : Non", "Réel : Oui"])
    for i in range(2):
        for j in range(2):
            color = "white" if cm[i, j] > cm.max() / 2 else "#1B2A4A"
            ax.text(j, i, labels[i, j], ha="center", va="center", fontsize=12,
                    color=color, fontweight="bold")
    ax.set_title("Matrice de confusion — CatBoost (test)",
                 fontsize=12, color="#1B2A4A", pad=12)
    for spine in ax.spines.values():
        spine.set_visible(False)
    fig.tight_layout()
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)


def generate_all_charts() -> dict:
    os.makedirs(CHARTS_DIR, exist_ok=True)
    df = load_merged_dataframe()
    paths = {
        "target": f"{CHARTS_DIR}/target_distribution.png",
        "overtime": f"{CHARTS_DIR}/overtime_rate.png",
        "revenue": f"{CHARTS_DIR}/revenue_by_target.png",
        "age": f"{CHARTS_DIR}/age_distribution.png",
        "features": f"{CHARTS_DIR}/feature_importance.png",
        "confusion": f"{CHARTS_DIR}/confusion_matrix.png",
    }
    chart_target_distribution(df, paths["target"])
    chart_overtime_rate(df, paths["overtime"])
    chart_revenue_by_target(df, paths["revenue"])
    chart_age_distribution(df, paths["age"])
    chart_feature_importance(paths["features"])
    chart_confusion_matrix(paths["confusion"])
    return paths


# ---------------------------------------------------------------------------
# 2. Helpers PowerPoint
# ---------------------------------------------------------------------------

# Transformation appliquée à toutes les coordonnées passées aux helpers, afin
# de laisser visible le bandeau décoratif (logo) en haut à gauche du modèle
# (groupe situé à L=0, T=0,42, W=1,14, H=1,11).
# Référentiel d'origine du code : L ∈ [0.3, 9.7], T ∈ [1.25, 5.5].
# Référentiel cible :              L ∈ [1.42, 9.59], T ∈ [1.65, 5.50].
_SX = 0.873
_SY = 0.905
_LX_EMU = Inches(1.12)
_LY_EMU = Inches(0.52)


def _tform(left, top, width, height):
    return (
        int(left * _SX) + _LX_EMU,
        int(top * _SY) + _LY_EMU,
        int(width * _SX),
        int(height * _SY),
    )


def _tform_pos(left, top):
    return int(left * _SX) + _LX_EMU, int(top * _SY) + _LY_EMU


def add_picture(slide, path, left, top, width, height):
    l, t, w, h = _tform(left, top, width, height)
    return slide.shapes.add_picture(path, l, t, width=w, height=h)



def remove_existing_slides(prs: Presentation) -> None:
    """Supprime les slides d'exemple du modèle pour repartir d'une base vierge."""
    sldIdLst = prs.slides._sldIdLst  # type: ignore[attr-defined]
    for sldId in list(sldIdLst):
        rId = sldId.get(
            "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"
        )
        prs.part.drop_rel(rId)
        sldIdLst.remove(sldId)


def get_layout(prs: Presentation, name: str):
    for layout in prs.slide_layouts:
        if layout.name == name:
            return layout
    raise KeyError(f"Layout introuvable : {name}")


def set_placeholder_text(slide, idx: int, text: str) -> None:
    for ph in slide.placeholders:
        if ph.placeholder_format.idx == idx:
            ph.text = text
            for p in ph.text_frame.paragraphs:
                for run in p.runs:
                    run.font.name = "Calibri"
            return
    raise KeyError(f"Placeholder idx={idx} introuvable")


def set_body_bullets(slide, idx: int, bullets: list[str], font_size: int = 14) -> None:
    for ph in slide.placeholders:
        if ph.placeholder_format.idx == idx:
            tf = ph.text_frame
            tf.clear()
            for i, item in enumerate(bullets):
                p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
                p.text = item
                p.level = 0
                for run in p.runs:
                    run.font.size = Pt(font_size)
            return
    raise KeyError(f"Placeholder idx={idx} introuvable")


def add_text_box(slide, left, top, width, height, text, font_size=12,
                 bold=False, color=NOIR, alignment=PP_ALIGN.LEFT, font_name="Calibri"):
    left, top, width, height = _tform(left, top, width, height)
    box = slide.shapes.add_textbox(left, top, width, height)
    tf = box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.alignment = alignment
    run = p.runs[0]
    run.font.size = Pt(font_size)
    run.font.bold = bold
    run.font.color.rgb = color
    run.font.name = font_name
    return box


def add_bullets_box(slide, left, top, width, height, items, font_size=11,
                    color=NOIR, spacing=Pt(4)):
    left, top, width, height = _tform(left, top, width, height)
    box = slide.shapes.add_textbox(left, top, width, height)
    tf = box.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = f"• {item}"
        p.space_after = spacing
        run = p.runs[0]
        run.font.size = Pt(font_size)
        run.font.color.rgb = color
        run.font.name = "Calibri"
    return box


def add_rect(slide, left, top, width, height, color, line_color=None):
    left, top, width, height = _tform(left, top, width, height)
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    if line_color is None:
        shape.line.fill.background()
    else:
        shape.line.color.rgb = line_color
    shape.shadow.inherit = False
    return shape


def add_kpi(slide, left, top, width, value, label, value_color=BLEU_MOYEN):
    height = Inches(0.85)
    box = add_rect(slide, left, top, width, height, BLANC, line_color=RGBColor(0xDD, 0xDD, 0xDD))
    box.line.width = Pt(0.75)
    add_text_box(slide, left, top + Inches(0.05), width, Inches(0.42),
                 value, font_size=20, bold=True, color=value_color, alignment=PP_ALIGN.CENTER)
    add_text_box(slide, left, top + Inches(0.48), width, Inches(0.32),
                 label, font_size=9, color=GRIS, alignment=PP_ALIGN.CENTER)


def add_table(slide, left, top, width, rows_data, header_color=BLEU_FONCE, font_size=10):
    rows = len(rows_data)
    cols = len(rows_data[0])
    height = Inches(0.32 * rows)
    left, top, width, height = _tform(left, top, width, height)
    table_shape = slide.shapes.add_table(rows, cols, left, top, width, height)
    table = table_shape.table
    for r, row in enumerate(rows_data):
        for c, val in enumerate(row):
            cell = table.cell(r, c)
            cell.text = str(val)
            for p in cell.text_frame.paragraphs:
                for run in p.runs:
                    run.font.size = Pt(font_size)
                    run.font.name = "Calibri"
                    if r == 0:
                        run.font.bold = True
                        run.font.color.rgb = BLANC
                    else:
                        run.font.color.rgb = NOIR
                p.alignment = PP_ALIGN.CENTER if (r == 0 or c > 0) else PP_ALIGN.LEFT
            if r == 0:
                cell.fill.solid()
                cell.fill.fore_color.rgb = header_color
            elif r % 2 == 0:
                cell.fill.solid()
                cell.fill.fore_color.rgb = GRIS_CLAIR
    return table_shape


# ---------------------------------------------------------------------------
# 3. Construction de la présentation
# ---------------------------------------------------------------------------


def build_presentation(charts: dict) -> Presentation:
    prs = Presentation(TEMPLATE_PATH)
    remove_existing_slides(prs)

    SW = prs.slide_width   # 10"
    SH = prs.slide_height  # 5.625"

    L_TITLE = get_layout(prs, "TITLE")
    L_TITLE_BODY = get_layout(prs, "TITLE_AND_BODY")
    L_TITLE_TWO = get_layout(prs, "TITLE_AND_TWO_COLUMNS")
    L_TITLE_ONLY = get_layout(prs, "TITLE_ONLY")
    L_BLANK = get_layout(prs, "BLANK")

    # ---------- Slide 1 — Titre ----------
    slide = prs.slides.add_slide(L_TITLE_ONLY)
    set_placeholder_text(slide, 0, "Classifiez automatiquement des informations")

    # Sous-titre — bandeau bleu foncé centré
    add_rect(slide, Inches(0.6), Inches(2.55), Inches(8.8), Inches(0.95),
             BLEU_FONCE)
    add_rect(slide, Inches(0.6), Inches(3.45), Inches(8.8), Inches(0.06),
             ORANGE)
    add_text_box(slide, Inches(0.6), Inches(2.78), Inches(8.8), Inches(0.55),
                 "Identifiez les causes d'attrition au sein d'une ESN",
                 font_size=22, bold=True, color=BLANC,
                 alignment=PP_ALIGN.CENTER)

    # Bloc auteur — carte blanche avec liseré bleu
    add_rect(slide, Inches(2.8), Inches(4.55), Inches(4.4), Inches(0.95),
             BLANC, line_color=BLEU_MOYEN)
    add_text_box(slide, Inches(2.8), Inches(4.62), Inches(4.4), Inches(0.4),
                 "TechNova Partners", font_size=15, bold=True,
                 color=BLEU_FONCE, alignment=PP_ALIGN.CENTER)
    add_text_box(slide, Inches(2.8), Inches(5.0), Inches(4.4), Inches(0.4),
                 "Lamine CAMARA   ·   Mars 2026", font_size=11,
                 color=GRIS, alignment=PP_ALIGN.CENTER)

    # ---------- Slide 2 — Les données ----------
    slide = prs.slides.add_slide(L_TITLE_ONLY)
    set_placeholder_text(slide, 0, "Les données")

    add_kpi(slide, Inches(0.4), Inches(1.25), Inches(2.1), "1 470", "Employés analysés")
    add_kpi(slide, Inches(2.6), Inches(1.25), Inches(2.1), "3 fichiers", "SIRH / Évaluations / Sondage")
    add_kpi(slide, Inches(4.8), Inches(1.25), Inches(2.1), "34 variables", "Avant nettoyage")
    add_kpi(slide, Inches(7.0), Inches(1.25), Inches(2.6), "16,1 %", "Taux de départ observé", ROUGE)

    add_table(slide, Inches(0.4), Inches(2.4), Inches(6.0), [
        ["Fichier", "Contenu", "Lignes", "Cols"],
        ["extrait_sirh.csv", "Données administratives (âge, salaire, poste…)", "1 470", "12"],
        ["extrait_eval.csv", "Satisfaction, évaluations, heures sup.", "1 470", "10"],
        ["extrait_sondage.csv", "Variable cible, distance, formation…", "1 470", "12"],
    ], font_size=9)

    add_picture(slide, charts["target"], Inches(6.5), Inches(2.3),
                             width=Inches(3.3), height=Inches(2.2))

    add_rect(slide, Inches(0.4), Inches(4.55), Inches(9.2), Inches(0.95),
             BLANC, line_color=BLEU_MOYEN)
    add_bullets_box(slide, Inches(0.55), Inches(4.6), Inches(9.0), Inches(0.9), [
        "Clé commune : identifiant employé (formats normalisés entre les 3 sources)",
        "Jointure interne — aucune perte de ligne, 0 valeur manquante, 0 doublon",
        "3 colonnes constantes exclues",
    ], font_size=10, color=BLEU_FONCE)

    # ---------- Slide 3 — Préparation des données ----------
    slide = prs.slides.add_slide(L_TITLE_ONLY)
    set_placeholder_text(slide, 0, "Préparation des données")

    cols = [
        ("Nettoyage", [
            "Normalisation des clés de jointure entre les 3 fichiers",
            "Conversion du % d'augmentation (texte → flottant)",
            "Suppression de 3 colonnes constantes",
            "Outliers conservés (valeurs cohérentes)",
        ]),
        ("Feature engineering", [
            "ratio_anciennete_experience : part de carrière chez TechNova",
            "satisfaction_moyenne : score global (échelle 1-4)",
            "ecart_evaluation : progression entre 2 évaluations",
            "anciennete_sans_promotion",
            "4 variables supprimées (multicolinéarité r > 0,75)",
        ]),
        ("Encodage et split", [
            "Variables binaires : mapping 0/1 (genre, heures sup.)",
            "Variables ordinales : mapping ordonné",
            "Variables nominales : OneHotEncoding",
            "Dataset final : 1 470 lignes × 40 features",
            "Split 80/20 stratifié",
        ]),
    ]
    col_w = Inches(3.1)
    for i, (titre, items) in enumerate(cols):
        x = Inches(0.3 + i * 3.25)
        add_rect(slide, x, Inches(1.25), col_w, Inches(4.0), GRIS_CLAIR)
        add_text_box(slide, x + Inches(0.15), Inches(1.32), col_w - Inches(0.3), Inches(0.4),
                     titre, font_size=13, bold=True, color=BLEU_MOYEN)
        add_bullets_box(slide, x + Inches(0.15), Inches(1.78), col_w - Inches(0.3), Inches(3.4),
                        items, font_size=10)

    # ---------- Slide 4 — Insights EDA 1 ----------
    slide = prs.slides.add_slide(L_TITLE_ONLY)
    set_placeholder_text(slide, 0, "Analyse exploratoire — facteurs clés (1/2)")

    insights1 = [
        ("Les heures supplémentaires : facteur n°1",
         ["30,5 % de départs chez les employés faisant des heures sup.",
          "vs 10,4 % sans heures sup.",
          "Risque multiplié par 3"],
         RGBColor(0xFD, 0xED, 0xEC), ROUGE),
        ("Les démissionnaires gagnent ~30 % de moins",
         ["Revenu moyen : 4 787 € (Oui) vs 6 833 € (Non)",
          "Médiane : 3 202 € vs 5 204 €",
          "Bas salaire + heures sup. → cocktail à risque"],
         RGBColor(0xEB, 0xF5, 0xFB), BLEU_MOYEN),
    ]
    for i, (titre, items, bg, accent) in enumerate(insights1):
        y = Inches(1.25 + i * 2.0)
        add_rect(slide, Inches(0.3), y, Inches(5.0), Inches(1.85), bg)
        add_text_box(slide, Inches(0.45), y + Inches(0.08), Inches(4.7), Inches(0.35),
                     titre, font_size=12, bold=True, color=accent)
        add_bullets_box(slide, Inches(0.45), y + Inches(0.5), Inches(4.7), Inches(1.3),
                        items, font_size=10)

    add_picture(slide, charts["overtime"], Inches(5.5), Inches(1.25),
                             width=Inches(4.3), height=Inches(2.0))
    add_picture(slide, charts["revenue"], Inches(5.5), Inches(3.3),
                             width=Inches(4.3), height=Inches(2.0))

    # ---------- Slide 5 — Insights EDA 2 ----------
    slide = prs.slides.add_slide(L_TITLE_ONLY)
    set_placeholder_text(slide, 0, "Analyse exploratoire — facteurs clés (2/2)")

    insights2 = [
        ("Les jeunes employés sont les plus vulnérables",
         ["Âge moyen des démissionnaires : 33,6 ans vs 37,6 ans",
          "Ancienneté médiane : 3 ans (Oui) vs 6 ans (Non)",
          "Profil : jeune, peu d'ancienneté, bas niveau hiérarchique"],
         RGBColor(0xE8, 0xF8, 0xF5), VERT),
        ("Les célibataires partent 2 fois plus",
         ["Taux : 25,5 % (célibataires) vs 12,5 % (mariés)",
          "Déplacements fréquents : 24,9 % vs 8,0 %",
          "Départements Commercial (20,6 %) et RH (19,0 %) les plus touchés"],
         RGBColor(0xFE, 0xF9, 0xE7), ORANGE),
    ]
    for i, (titre, items, bg, accent) in enumerate(insights2):
        y = Inches(1.25 + i * 2.0)
        add_rect(slide, Inches(0.3), y, Inches(5.0), Inches(1.85), bg)
        add_text_box(slide, Inches(0.45), y + Inches(0.08), Inches(4.7), Inches(0.35),
                     titre, font_size=12, bold=True, color=accent)
        add_bullets_box(slide, Inches(0.45), y + Inches(0.5), Inches(4.7), Inches(1.3),
                        items, font_size=10)

    add_picture(slide, charts["age"], Inches(5.5), Inches(1.6),
                             width=Inches(4.3), height=Inches(2.6))

    add_rect(slide, Inches(0.3), Inches(5.25), Inches(9.4), Inches(0.35), BLEU_FONCE)
    add_text_box(slide, Inches(0.4), Inches(5.27), Inches(9.2), Inches(0.32),
                 "Profil type : jeune (~32 ans), célibataire, faible ancienneté, "
                 "bas salaire, fait des heures sup., ne participe pas au PEE.",
                 font_size=10, color=BLANC)

    # ---------- Slide 6 — Méthodologie ----------
    slide = prs.slides.add_slide(L_TITLE_ONLY)
    set_placeholder_text(slide, 0, "Méthodologie de modélisation")

    methodo = [
        ("Approche", [
            "Classification binaire (départ Oui/Non)",
            "Classes déséquilibrées (16 % / 84 %)",
            "Métrique prioritaire : recall",
            "Manquer un départ coûte plus cher qu'une fausse alerte",
        ]),
        ("Modèles testés", [
            "Baseline : DummyClassifier",
            "Linéaire : LogisticRegression",
            "Non-linéaires : RandomForest, XGBoost, CatBoost",
            "Gestion déséquilibre : class_weight, scale_pos_weight",
            "Resampling testé : SMOTE, undersampling, SMOTETomek",
            "Retenu : CatBoost (meilleur F1 + stabilité)",
        ]),
        ("Validation et optimisation", [
            "Split train/test 80/20 stratifié",
            "Cross-validation 5 folds stratifiés",
            "Optimisation du seuil (optimal ≈ 0,50)",
            "Fine-tuning : RandomizedSearchCV (100 combi., 5 folds)",
            "Métriques : recall, précision, F1, AUC-PR",
        ]),
    ]
    for i, (titre, items) in enumerate(methodo):
        x = Inches(0.3 + i * 3.25)
        add_rect(slide, x, Inches(1.25), Inches(3.1), Inches(4.1), GRIS_CLAIR)
        add_text_box(slide, x + Inches(0.15), Inches(1.32), Inches(2.8), Inches(0.4),
                     titre, font_size=13, bold=True, color=BLEU_MOYEN)
        add_bullets_box(slide, x + Inches(0.15), Inches(1.8), Inches(2.8), Inches(3.5),
                        items, font_size=9)

    # ---------- Slide 7 — Performance ----------
    slide = prs.slides.add_slide(L_TITLE_ONLY)
    set_placeholder_text(slide, 0, "Performance du modèle CatBoost")

    add_kpi(slide, Inches(0.3), Inches(1.25), Inches(2.2), "55,3 %", "Recall (départs détectés)")
    add_kpi(slide, Inches(2.6), Inches(1.25), Inches(2.2), "57,8 %", "Précision")
    add_kpi(slide, Inches(4.9), Inches(1.25), Inches(2.2), "0,57", "F1 (classe départ)")
    add_kpi(slide, Inches(7.2), Inches(1.25), Inches(2.4), "0,60", "AUC-PR")

    add_table(slide, Inches(0.3), Inches(2.4), Inches(5.6), [
        ["Modèle", "Recall", "Précision", "F1"],
        ["DummyClassifier", "0,00", "0,00", "0,00"],
        ["LogisticRegression", "0,34", "0,64", "0,44"],
        ["RandomForest", "0,15", "0,54", "0,23"],
        ["CatBoost (retenu)", "0,55", "0,58", "0,57"],
        ["CatBoost (tuné)", "0,68", "0,41", "0,51"],
    ], font_size=9)

    add_picture(slide, charts["confusion"], Inches(6.0), Inches(2.4),
                             width=Inches(3.7), height=Inches(2.9))

    add_bullets_box(slide, Inches(0.3), Inches(4.85), Inches(5.6), Inches(0.7), [
        "Sur 47 départs réels : 26 détectés (55 %), 21 manqués",
        "19 fausses alertes : coût faible (entretien préventif)",
    ], font_size=9)

    # ---------- Slide 8 — Top facteurs ----------
    slide = prs.slides.add_slide(L_TITLE_ONLY)
    set_placeholder_text(slide, 0, "Causes de départ — facteurs les plus influents")

    add_picture(slide, charts["features"], Inches(0.3), Inches(1.25),
                             width=Inches(5.6), height=Inches(3.6))

    facteurs = [
        ("1. Heures supplémentaires", "Risque × 3 (30,5 % vs 10,4 %)", ROUGE),
        ("2. Participation au PEE", "Marqueur fort de désengagement", BLEU_MOYEN),
        ("3. Revenu mensuel", "< 3 000 € : population à risque", ORANGE),
        ("4. Ancienneté sans promotion", "Sentiment de stagnation", VERT),
        ("5. Satisfaction moyenne", "Seuil critique : 2,5 / 4", BLEU_CLAIR),
        ("6. Âge", "Transition autour de 33-35 ans", GRIS),
    ]
    for i, (titre, desc, couleur) in enumerate(facteurs):
        y = Inches(1.25 + i * 0.65)
        add_rect(slide, Inches(6.05), y, Inches(3.7), Inches(0.6), GRIS_CLAIR)
        add_rect(slide, Inches(6.05), y, Inches(0.08), Inches(0.6), couleur)
        add_text_box(slide, Inches(6.2), y + Inches(0.04), Inches(3.5), Inches(0.28),
                     titre, font_size=10, bold=True, color=couleur)
        add_text_box(slide, Inches(6.2), y + Inches(0.3), Inches(3.5), Inches(0.28),
                     desc, font_size=9, color=NOIR)

    # ---------- Slide 9 — Direction des effets (SHAP) ----------
    slide = prs.slides.add_slide(L_TITLE_ONLY)
    set_placeholder_text(slide, 0, "Direction des effets — analyse SHAP")

    add_table(slide, Inches(0.3), Inches(1.25), Inches(9.4), [
        ["Facteur", "Situation à risque", "Effet départ", "Situation protectrice", "Effet rétention"],
        ["Heures supplémentaires", "Fait des heures sup.", "Très fort (+0,45)", "Pas d'heures sup.", "Fort (-0,30)"],
        ["Participation PEE", "0 participation", "Fort (+0,25)", "≥ 1 participation", "Fort (-0,20 à -0,35)"],
        ["Revenu mensuel", "< 3 000 €/mois", "Modéré à fort", "> 7 000 €/mois", "Modéré (négatif)"],
        ["Satisfaction moyenne", "Score < 2,5 / 4", "Fort (+0,25)", "Score > 3,0 / 4", "Modéré (négatif)"],
        ["Âge", "< 33 ans", "Modéré (+0,10 à +0,22)", "> 35 ans", "Modéré (négatif)"],
        ["Ancienneté sans promo", "0-2 ans", "Modéré (positif)", "> 5 ans", "Modéré (négatif)"],
    ], font_size=9)

    add_rect(slide, Inches(0.3), Inches(4.2), Inches(9.4), Inches(1.3), RGBColor(0xFE, 0xF9, 0xE7))
    add_text_box(slide, Inches(0.45), Inches(4.27), Inches(9.1), Inches(0.3),
                 "Lecture clé pour les RH", font_size=11, bold=True, color=ORANGE)
    add_bullets_box(slide, Inches(0.45), Inches(4.55), Inches(9.1), Inches(0.95), [
        "Supprimer les heures sup. divise le risque de départ par 3",
        "Le PEE agit comme un « ancrage » : les employés investis sont nettement plus fidèles",
        "Cumul bas salaire + heures sup. + pas de PEE = cocktail le plus explosif",
        "Seuil critique de satisfaction : 2,5 / 4",
    ], font_size=9)

    # ---------- Slide 10 — Exemples individuels ----------
    slide = prs.slides.add_slide(L_TITLE_ONLY)
    set_placeholder_text(slide, 0, "Exemples individuels — explications SHAP locales")

    exemples = [
        ("Départ détecté (vrai positif)", ROUGE, RGBColor(0xFD, 0xED, 0xEC),
         "Heures sup. (+0,86), pas de PEE (+0,29), peu d'expérience (+0,23). "
         "Le modèle identifie un cumul de facteurs de risque cohérent avec le départ observé."),
        ("Maintien détecté (vrai négatif)", VERT, RGBColor(0xE8, 0xF8, 0xF5),
         "Pas d'heures sup. (−0,30), bon revenu (−0,25), participe au PEE (−0,24). "
         "Tous les facteurs protecteurs sont réunis."),
        ("Fausse alerte (faux positif)", ORANGE, RGBColor(0xFE, 0xF9, 0xE7),
         "Cumule heures sup. (+0,31), faible revenu (+0,28), déplacements (+0,28), pas de PEE (+0,28). "
         "L'employé est resté ; un entretien préventif aurait été utile."),
        ("Départ manqué (faux négatif)", BLEU_CLAIR, RGBColor(0xEB, 0xF5, 0xFB),
         "Heures sup. (+0,43) compensées par PEE (−0,32), bonne satisfaction (−0,25), bon revenu (−0,21). "
         "Départ probablement lié à des facteurs non mesurés."),
    ]
    for i, (titre, accent, bg, desc) in enumerate(exemples):
        x = Inches(0.3 + (i % 2) * 4.85)
        y = Inches(1.25 + (i // 2) * 2.05)
        add_rect(slide, x, y, Inches(4.7), Inches(1.9), bg)
        add_rect(slide, x, y, Inches(0.08), Inches(1.9), accent)
        add_text_box(slide, x + Inches(0.15), y + Inches(0.08), Inches(4.5), Inches(0.35),
                     titre, font_size=11, bold=True, color=accent)
        add_text_box(slide, x + Inches(0.15), y + Inches(0.45), Inches(4.5), Inches(1.4),
                     desc, font_size=9, color=NOIR)

    # ---------- Slide 11 — Recommandations RH ----------
    slide = prs.slides.add_slide(L_TITLE_ONLY)
    set_placeholder_text(slide, 0, "Recommandations pour le département RH")

    recos = [
        ("PRIORITÉ 1", "Surveiller et réduire les heures supplémentaires",
         "Suivi de la charge de travail et alertes au-delà d'un seuil. Levier le plus puissant.",
         ROUGE, "Impact : très élevé"),
        ("PRIORITÉ 2", "Promouvoir le Plan d'Épargne Entreprise (PEE)",
         "Encourager la participation dès l'onboarding. Lien financier et psychologique.",
         ORANGE, "Impact : élevé"),
        ("PRIORITÉ 3", "Revaloriser les bas salaires",
         "Cibler les employés < 3 000 €, surtout ceux faisant des heures sup.",
         BLEU_MOYEN, "Impact : élevé"),
        ("PRIORITÉ 4", "Accompagner les jeunes recrues (< 33 ans)",
         "Renforcer onboarding, suivi managérial et perspectives d'évolution rapides.",
         VERT, "Impact : modéré à élevé"),
        ("PRIORITÉ 5", "Monitorer la satisfaction (seuil 2,5 / 4)",
         "Entretiens préventifs lorsque le score passe sous le seuil critique.",
         BLEU_CLAIR, "Impact : modéré"),
    ]
    for i, (prio, titre, desc, couleur, impact) in enumerate(recos):
        y = Inches(1.25 + i * 0.78)
        add_rect(slide, Inches(0.3), y, Inches(9.4), Inches(0.7), GRIS_CLAIR)
        add_rect(slide, Inches(0.3), y, Inches(0.08), Inches(0.7), couleur)
        add_text_box(slide, Inches(0.45), y + Inches(0.05), Inches(1.3), Inches(0.3),
                     prio, font_size=9, bold=True, color=couleur)
        add_text_box(slide, Inches(1.8), y + Inches(0.05), Inches(6.0), Inches(0.3),
                     titre, font_size=11, bold=True, color=NOIR)
        add_text_box(slide, Inches(1.8), y + Inches(0.34), Inches(6.0), Inches(0.32),
                     desc, font_size=9, color=GRIS)
        add_text_box(slide, Inches(7.85), y + Inches(0.2), Inches(1.7), Inches(0.32),
                     impact, font_size=9, bold=True, color=couleur, alignment=PP_ALIGN.RIGHT)

    # ---------- Slide 12 — Limites & perspectives ----------
    slide = prs.slides.add_slide(L_TITLE_ONLY)
    set_placeholder_text(slide, 0, "Limites et perspectives")

    add_rect(slide, Inches(0.3), Inches(1.25), Inches(4.6), Inches(3.6),
             RGBColor(0xFD, 0xED, 0xEC))
    add_text_box(slide, Inches(0.45), Inches(1.32), Inches(4.3), Inches(0.35),
                 "Limites du modèle", font_size=13, bold=True, color=ROUGE)
    add_bullets_box(slide, Inches(0.45), Inches(1.75), Inches(4.3), Inches(3.0), [
        "Recall de 55 % : 45 % des départs encore manqués",
        "19 fausses alertes / 45 : nécessite un filtre humain",
        "Facteurs non mesurés : management direct, opportunités externes, événements personnels",
        "Données statiques (pas de suivi longitudinal)",
        "Déséquilibre des classes (16 % de départs)",
    ], font_size=10)

    add_rect(slide, Inches(5.1), Inches(1.25), Inches(4.6), Inches(3.6),
             RGBColor(0xE8, 0xF8, 0xF5))
    add_text_box(slide, Inches(5.25), Inches(1.32), Inches(4.3), Inches(0.35),
                 "Pistes d'amélioration", font_size=13, bold=True, color=VERT)
    add_bullets_box(slide, Inches(5.25), Inches(1.75), Inches(4.3), Inches(3.0), [
        "Enrichir les données : qualité du management, satisfaction client, résultats commerciaux",
        "Suivi longitudinal pour détecter les tendances",
        "Déployer le modèle en production : scoring mensuel",
        "Tableau de bord RH avec indicateurs d'alerte",
        "Mesurer l'impact des actions correctives (A/B testing)",
    ], font_size=10)

    add_rect(slide, Inches(0.3), Inches(5.0), Inches(9.4), Inches(0.5), BLEU_FONCE)
    add_text_box(slide, Inches(0.45), Inches(5.05), Inches(9.1), Inches(0.4),
                 "Un premier outil objectif et data-driven : combiné à l'expertise RH, "
                 "il fait passer d'une approche réactive à une démarche préventive.",
                 font_size=10, color=BLANC)

    return prs


# ---------------------------------------------------------------------------
# 4. Point d'entrée
# ---------------------------------------------------------------------------


def main() -> None:
    print("→ Génération des graphiques…")
    charts = generate_all_charts()
    for k, p in charts.items():
        print(f"   • {k}: {p}")
    print("→ Construction de la présentation…")
    prs = build_presentation(charts)
    prs.save(OUTPUT_PPTX)
    print(f"✓ Présentation générée : {OUTPUT_PPTX}")
    print(f"  Nombre de slides : {len(prs.slides)}")


if __name__ == "__main__":
    main()
