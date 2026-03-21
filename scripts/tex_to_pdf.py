#!/usr/bin/env python3
"""
Convert paper1-foundation/main.tex → PDF using reportlab.

Not a full LaTeX engine — renders structural content with Unicode math
in a clean, readable layout suitable for email attachment to Gozzini.
"""

import re
import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
)
from reportlab.lib.colors import black, grey


# ── LaTeX → plain text substitutions ──
MATH_MAP = {
    r"\Delta S": "DeltaS",
    r"\DS": "DeltaS",
    r"\tanh": "tanh",
    r"\sigma": "sigma",
    r"\alpha": "alpha",
    r"\beta": "beta",
    r"\gamma": "gamma",
    r"\delta": "delta",
    r"\theta": "theta",
    r"\lambda": "lambda",
    r"\mu": "mu",
    r"\nu": "nu",
    r"\pi": "pi",
    r"\rho": "rho",
    r"\chi": "chi",
    r"\tau": "tau",
    r"\phi": "phi",
    r"\omega": "omega",
    r"\Omega": "Omega",
    r"\Lambda": "Lambda",
    r"\Sigma": "Sigma",
    r"\infty": "infinity",
    r"\partial": "d",
    r"\nabla": "nabla",
    r"\times": " x ",
    r"\cdot": ".",
    r"\approx": "~",
    r"\sim": "~",
    r"\leq": "<=",
    r"\geq": ">=",
    r"\neq": "!=",
    r"\equiv": "=",
    r"\pm": "+/-",
    r"\to": "->",
    r"\rightarrow": "->",
    r"\forall": "for all",
    r"\exists": "exists",
    r"\in": "in",
    r"\sqrt": "sqrt",
    r"\sech": "sech",
    r"\cosh": "cosh",
    r"\sinh": "sinh",
    r"\operatorname{sech}": "sech",
    r"\mathrm{SU}": "SU",
    r"\mathrm{U}": "U",
    r"\mathrm{PG}": "PG",
    r"\mathrm{PGL}": "PGL",
    r"\mathrm{Cl}": "Cl",
    r"\mathrm{Pl}": "Pl",
    r"\mathrm{gen}": "gen",
    r"\mathrm{CP}": "CP",
    r"\mathrm{PMNS}": "PMNS",
    r"\mathrm{CKM}": "CKM",
    r"\mathrm{DM}": "DM",
    r"\mathrm{QCD}": "QCD",
    r"\mathrm{exp}": "exp",
    r"\mathrm{Sakharov}": "Sakharov",
    r"\mathbb{R}": "R",
    r"\mathbb{F}_3": "F_3",
    r"\mathbb{F}": "F",
    r"\mathcal{L}": "L",
    r"\PG": "PG(2,F_3)",
    r"\PGL": "PGL(3,F_3)",
    r"\Fthree": "F_3",
    r"\dCP": "delta_CP",
    r"\PMNS": "U_PMNS",
    r"\CKM": "V_CKM",
    r"\Mpl": "M_Pl",
    r"\Mstar": "M*",
    r"\OmL": "Omega_Lambda",
    r"\OmDM": "Omega_DM",
    r"\Omb": "Omega_b",
    r"\quad": "  ",
    r"\qquad": "    ",
    r"\,": " ",
    r"\;": " ",
    r"\!": "",
    r"\\": " ",
    r"\&": "&amp;",
    r"\%": "%",
    r"\'": "'",
    r"---": " -- ",
    r"--": " - ",
    r"~": " ",
}


def clean_latex(text):
    """Convert LaTeX to plain text."""
    text = re.sub(r"(?<!\\)%.*$", "", text, flags=re.MULTILINE)
    text = re.sub(r"\\binom\{([^}]+)\}\{([^}]+)\}", r"C(\1,\2)", text)
    text = re.sub(r"\\Comb\{([^}]+)\}\{([^}]+)\}", r"C(\1,\2)", text)
    text = re.sub(r"\\frac\{([^}]+)\}\{([^}]+)\}", r"\1/\2", text)
    text = re.sub(r"\\tfrac\{([^}]+)\}\{([^}]+)\}", r"\1/\2", text)
    text = re.sub(r"\\textbf\{([^}]+)\}", r"<b>\1</b>", text)
    text = re.sub(r"\\textit\{([^}]+)\}", r"<i>\1</i>", text)
    text = re.sub(r"\\texttt\{([^}]+)\}", r"<font face='Courier'>\1</font>", text)
    text = re.sub(r"\\emph\{([^}]+)\}", r"<i>\1</i>", text)
    text = re.sub(r"\\text\{([^}]+)\}", r"\1", text)
    text = re.sub(r"\\href\{[^}]+\}\{([^}]+)\}", r"\1", text)
    text = re.sub(r"\\url\{([^}]+)\}", r"\1", text)
    text = re.sub(r"\\cite\[([^]]+)\]\{([^}]+)\}", r"[\2, \1]", text)
    text = re.sub(r"\\cite\{([^}]+)\}", r"[\1]", text)
    text = re.sub(r"\\[Cc]ref\{([^}]+)\}", r"Sec. \1", text)
    text = re.sub(r"\\label\{[^}]+\}", "", text)
    text = re.sub(r"\\thanks\{[^}]*\}", "", text)

    for latex, repl in sorted(MATH_MAP.items(), key=lambda x: -len(x[0])):
        text = text.replace(latex, repl)

    text = re.sub(r"\^\{([^}]+)\}", r"^\1", text)
    text = re.sub(r"_\{([^}]+)\}", r"_\1", text)
    text = text.replace("$", "")
    text = text.replace("{", "").replace("}", "")
    text = re.sub(r"  +", " ", text)
    # Escape XML entities for reportlab
    text = text.replace("&", "&amp;").replace("&amp;amp;", "&amp;")
    text = text.replace("<b>", "BOLDSTART").replace("</b>", "BOLDEND")
    text = text.replace("<i>", "ITALSTART").replace("</i>", "ITALEND")
    text = text.replace("<", "&lt;").replace(">", "&gt;")
    text = text.replace("BOLDSTART", "<b>").replace("BOLDEND", "</b>")
    text = text.replace("ITALSTART", "<i>").replace("ITALEND", "</i>")
    return text.strip()


def parse_tex(tex_path):
    """Parse LaTeX into structure."""
    with open(tex_path) as f:
        content = f.read()

    title_m = re.search(r"\\title\{(.+?)\}", content, re.DOTALL)
    title = clean_latex(title_m.group(1)) if title_m else "Untitled"
    title = re.sub(r"\s+", " ", title)

    author_m = re.search(r"\\author\{(.+?)\}", content, re.DOTALL)
    author = clean_latex(author_m.group(1)) if author_m else ""

    affil_m = re.search(r"\\affiliation\{(.+?)\}", content, re.DOTALL)
    affiliation = clean_latex(affil_m.group(1)) if affil_m else ""

    abstract_m = re.search(
        r"\\begin\{abstract\}(.+?)\\end\{abstract\}", content, re.DOTALL
    )
    abstract = clean_latex(abstract_m.group(1)) if abstract_m else ""

    preprint_m = re.search(r"\\preprint\{(.+?)\}", content)
    preprint = preprint_m.group(1) if preprint_m else ""

    pacs_m = re.search(r"\\pacs\{(.+?)\}", content)
    pacs = pacs_m.group(1) if pacs_m else ""

    sections = []
    parts = re.split(r"\\section\{(.+?)\}", content)
    for i in range(1, len(parts), 2):
        sec_title = clean_latex(parts[i])
        sec_content = parts[i + 1] if i + 1 < len(parts) else ""
        sections.append((sec_title, sec_content))

    bib_m = re.search(
        r"\\begin\{thebibliography\}.+?\\end\{thebibliography\}",
        content, re.DOTALL
    )
    bib_entries = []
    if bib_m:
        items = re.findall(
            r"\\bibitem\{([^}]+)\}\s*(.+?)(?=\\bibitem|\\end\{thebibliography\})",
            bib_m.group(0), re.DOTALL
        )
        for key, entry in items:
            bib_entries.append((key, clean_latex(entry.strip())))

    return {
        "title": title,
        "author": author,
        "affiliation": affiliation,
        "preprint": preprint,
        "pacs": pacs,
        "abstract": abstract,
        "sections": sections,
        "bibliography": bib_entries,
    }


def process_section(raw):
    """Convert section LaTeX to list of paragraph strings."""
    raw = re.sub(
        r"\\begin\{acknowledgments\}.*?\\end\{acknowledgments\}",
        "", raw, flags=re.DOTALL
    )

    # Theorem environments
    raw = re.sub(
        r"\\begin\{(theorem|definition|corollary)\}(\[([^\]]+)\])?",
        lambda m: "\n<b>" + m.group(1).capitalize()
        + (f" ({m.group(3)})" if m.group(3) else "") + ".</b> ",
        raw
    )
    raw = re.sub(
        r"\\begin\{proof\}(\[([^\]]+)\])?",
        lambda m: "\n<i>Proof" + (f" ({m.group(2)})" if m.group(2) else "") + ".</i> ",
        raw
    )
    raw = re.sub(r"\\end\{(theorem|proof|definition|corollary)\}", "\n", raw)

    # Equations
    raw = re.sub(
        r"\\begin\{equation\}(.+?)\\end\{equation\}",
        lambda m: "\nEQ: " + clean_latex(m.group(1)).strip() + "\n",
        raw, flags=re.DOTALL
    )
    raw = re.sub(
        r"\\begin\{align\}(.+?)\\end\{align\}",
        lambda m: "\nEQ: " + clean_latex(m.group(1)).strip() + "\n",
        raw, flags=re.DOTALL
    )

    # Tables (simplified)
    def table_repl(m):
        tab_content = m.group(0)
        cap_m = re.search(r"\\caption\{(.+?)\}", tab_content, re.DOTALL)
        caption = clean_latex(cap_m.group(1)) if cap_m else ""
        tab_m = re.search(
            r"\\begin\{tabular\}\{[^}]+\}(.+?)\\end\{tabular\}",
            tab_content, re.DOTALL
        )
        if tab_m:
            rows_raw = tab_m.group(1).strip()
            result = ""
            if caption:
                result += f"\nTABLE_CAPTION:{caption}\n"
            for row in rows_raw.split("\\\\"):
                row = row.strip()
                if not row or "colrule" in row or "hline" in row:
                    continue
                cells = [clean_latex(c.strip()) for c in row.split("&")]
                result += "TABLE_ROW:" + "|".join(cells) + "\n"
            return result
        return ""

    raw = re.sub(
        r"\\begin\{table\*?\}.*?\\end\{table\*?\}",
        table_repl, raw, flags=re.DOTALL
    )
    raw = re.sub(r"\\begin\{ruledtabular\}(.+?)\\end\{ruledtabular\}", r"\1", raw, flags=re.DOTALL)

    # Lists
    raw = re.sub(r"\\begin\{(itemize|enumerate)\}", "", raw)
    raw = re.sub(r"\\end\{(itemize|enumerate)\}", "", raw)

    # Number the enumerate items
    counter = [0]

    def item_repl(_m):
        counter[0] += 1
        return f"\n  {counter[0]}. "

    raw = re.sub(r"\\item\s*", item_repl, raw)

    cleaned = clean_latex(raw)
    return [p.strip() for p in re.split(r"\n\n+", cleaned) if p.strip()]


def build_pdf(data, out_path):
    """Build the PDF."""
    styles = getSampleStyleSheet()

    # Custom styles
    styles.add(ParagraphStyle(
        "PaperTitle", parent=styles["Title"],
        fontSize=18, leading=22, alignment=TA_CENTER,
        spaceAfter=6,
    ))
    styles.add(ParagraphStyle(
        "Author", parent=styles["Normal"],
        fontSize=13, alignment=TA_CENTER, spaceAfter=2,
    ))
    styles.add(ParagraphStyle(
        "Affil", parent=styles["Normal"],
        fontSize=10, alignment=TA_CENTER, textColor=grey,
        spaceAfter=2,
    ))
    styles.add(ParagraphStyle(
        "Abstract", parent=styles["Normal"],
        fontSize=9.5, leading=13, alignment=TA_JUSTIFY,
        leftIndent=30, rightIndent=30, spaceAfter=12,
    ))
    styles.add(ParagraphStyle(
        "SectionHead", parent=styles["Heading1"],
        fontSize=13, leading=16, spaceBefore=16, spaceAfter=6,
        textColor=black,
    ))
    styles.add(ParagraphStyle(
        "Body", parent=styles["Normal"],
        fontSize=10, leading=13, alignment=TA_JUSTIFY,
        spaceAfter=6,
    ))
    styles.add(ParagraphStyle(
        "Equation", parent=styles["Normal"],
        fontSize=10, leading=13, fontName="Courier",
        leftIndent=30, spaceAfter=6, spaceBefore=4,
    ))
    styles.add(ParagraphStyle(
        "TableCaption", parent=styles["Normal"],
        fontSize=9, leading=12, fontName="Helvetica-Bold",
        spaceBefore=8, spaceAfter=4,
    ))
    styles.add(ParagraphStyle(
        "BibEntry", parent=styles["Normal"],
        fontSize=8.5, leading=11, spaceAfter=3,
    ))

    doc = SimpleDocTemplate(
        out_path, pagesize=A4,
        leftMargin=20 * mm, rightMargin=20 * mm,
        topMargin=20 * mm, bottomMargin=20 * mm,
    )

    story = []

    # Title
    story.append(Spacer(1, 15 * mm))
    if data["preprint"]:
        story.append(Paragraph(
            f"<font face='Courier' size='9' color='grey'>{data['preprint']}</font>",
            ParagraphStyle("pre", alignment=TA_CENTER),
        ))
        story.append(Spacer(1, 8 * mm))

    story.append(Paragraph(data["title"], styles["PaperTitle"]))
    story.append(Spacer(1, 4 * mm))
    story.append(Paragraph(data["author"], styles["Author"]))
    story.append(Paragraph(data["affiliation"], styles["Affil"]))
    story.append(Paragraph(
        "<font face='Courier' size='8' color='grey'>"
        "ORCID: 0009-0004-8489-0449 | revdrstu@outlook.com</font>",
        ParagraphStyle("orcid", alignment=TA_CENTER),
    ))
    story.append(Spacer(1, 3 * mm))
    story.append(Paragraph("March 2026", styles["Affil"]))

    if data["pacs"]:
        story.append(Paragraph(
            f"<font face='Courier' size='8' color='grey'>PACS: {data['pacs']}</font>",
            ParagraphStyle("pacs", alignment=TA_CENTER),
        ))

    story.append(Spacer(1, 6 * mm))
    story.append(Paragraph("<b>Abstract</b>", styles["Body"]))
    story.append(Paragraph(data["abstract"], styles["Abstract"]))
    story.append(Spacer(1, 4 * mm))

    # Sections
    roman = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI"]
    for i, (sec_title, sec_raw) in enumerate(data["sections"]):
        paragraphs = process_section(sec_raw)
        num = roman[i] if i < len(roman) else str(i + 1)
        story.append(Paragraph(f"{num}. {sec_title}", styles["SectionHead"]))

        # Collect table rows
        table_rows = []
        table_caption = ""

        for para in paragraphs:
            if para.startswith("TABLE_CAPTION:"):
                table_caption = para[len("TABLE_CAPTION:"):]
                continue
            if para.startswith("TABLE_ROW:"):
                cells = para[len("TABLE_ROW:"):].split("|")
                table_rows.append(cells)
                continue

            # Flush any pending table
            if table_rows and not para.startswith("TABLE_"):
                if table_caption:
                    story.append(Paragraph(
                        f"Table: {table_caption}", styles["TableCaption"]
                    ))
                t = Table(table_rows)
                t.setStyle(TableStyle([
                    ("FONTSIZE", (0, 0), (-1, -1), 7.5),
                    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                    ("LINEBELOW", (0, 0), (-1, 0), 0.5, black),
                    ("LINEBELOW", (0, -1), (-1, -1), 0.5, black),
                    ("TOPPADDING", (0, 0), (-1, -1), 2),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
                ]))
                story.append(t)
                story.append(Spacer(1, 4 * mm))
                table_rows = []
                table_caption = ""

            if para.startswith("EQ:"):
                eq_text = para[3:].strip()
                story.append(Paragraph(eq_text, styles["Equation"]))
            else:
                story.append(Paragraph(para, styles["Body"]))

        # Flush trailing table
        if table_rows:
            if table_caption:
                story.append(Paragraph(
                    f"Table: {table_caption}", styles["TableCaption"]
                ))
            t = Table(table_rows)
            t.setStyle(TableStyle([
                ("FONTSIZE", (0, 0), (-1, -1), 7.5),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("LINEBELOW", (0, 0), (-1, 0), 0.5, black),
                ("LINEBELOW", (0, -1), (-1, -1), 0.5, black),
                ("TOPPADDING", (0, 0), (-1, -1), 2),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
            ]))
            story.append(t)
            story.append(Spacer(1, 4 * mm))

    # Bibliography
    if data["bibliography"]:
        story.append(Paragraph("References", styles["SectionHead"]))
        for key, entry in data["bibliography"]:
            story.append(Paragraph(f"[{key}] {entry}", styles["BibEntry"]))

    doc.build(story)
    return doc.page


def main():
    tex_path = sys.argv[1] if len(sys.argv) > 1 else "papers/paper1-foundation/main.tex"
    out_path = sys.argv[2] if len(sys.argv) > 2 else "paper/BRT_paper1_foundation.pdf"

    print(f"Parsing {tex_path}...")
    data = parse_tex(tex_path)

    print(f"  Title: {data['title']}")
    print(f"  Author: {data['author']}")
    print(f"  Sections: {len(data['sections'])}")

    build_pdf(data, out_path)
    print(f"\n  PDF written -> {out_path}")


if __name__ == "__main__":
    main()
