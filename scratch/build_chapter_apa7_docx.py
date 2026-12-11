# -*- coding: utf-8 -*-
import os
import re
import shutil
import subprocess
import tempfile
import zipfile
import xml.etree.ElementTree as ET

WORKDIR = "/Users/sg/Project/SNA"
SUBNOTE_DIR = os.path.join(WORKDIR, "subnote")

# Locate reference APA7 docx (handle macOS NFD/NFC filenames)
REF_DOCX = None
for fn in os.listdir(SUBNOTE_DIR):
    if "Safety_Culture" in fn and fn.endswith(".docx"):
        REF_DOCX = os.path.join(SUBNOTE_DIR, fn)
        break
assert REF_DOCX and os.path.exists(REF_DOCX), "Reference APA7 docx not found!"

CHAPTERS = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17]

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
ET.register_namespace("w", W_NS)
ET.register_namespace("r", R_NS)


def w_tag(name):
    return f"{{{W_NS}}}{name}"


def parse_chapter_meta(md_text, ch_num):
    """Extract Korean title, English title, author, source, DOI from subnote markdown."""
    lines = md_text.splitlines()
    title_ko = f"제{ch_num}장 서브노트"
    title_en = ""
    author = ""
    source = ""
    doi = ""

    for line in lines[:25]:
        s = line.strip()
        if s.startswith("# ") and title_ko == f"제{ch_num}장 서브노트":
            title_ko = re.sub(r"^#\s+", "", s)
            title_ko = re.sub(r"\s*\(Sub-Note\)\s*$", "", title_ko, flags=re.I)
        elif "**원제**" in s:
            title_en = re.sub(r".*\*\*원제\*\*\s*:?\s*", "", s).strip()
            title_en = re.sub(r"^CHAPTER\s+\d+\.?\s*", "", title_en, flags=re.I).strip()
        elif "**저자**" in s:
            author = re.sub(r".*\*\*저자\*\*\s*:?\s*", "", s).strip()
            author = re.sub(r"</?sup>", "", author)
            author = re.sub(r"\*", "", author)
        elif "**출처**" in s:
            source = re.sub(r".*\*\*출처\*\*\s*:?\s*", "", s).strip().replace("*", "")
        elif "**DOI**" in s:
            doi = re.sub(r".*\*\*DOI\*\*\s*:?\s*", "", s).strip().strip("`")

    # Build concise bilingual cover subtitle
    if title_en:
        # Title-case ALL CAPS English titles cleanly
        if title_en.isupper():
            title_en_clean = title_en.title()
        else:
            title_en_clean = title_en
        cover_subtitle = f"Chapter {ch_num}. {title_en_clean}"
    else:
        cover_subtitle = f"Chapter {ch_num}"

    return {
        "ch_num": ch_num,
        "title_ko": title_ko,
        "title_en": title_en,
        "cover_subtitle": cover_subtitle,
        "author": author,
        "source": source,
        "doi": doi,
    }


def mermaid_to_markdown_table(mermaid_code):
    """Convert a Mermaid flowchart block into a clean APA7 structured table."""
    subgraphs = re.findall(r'subgraph\s+\S+\s*\["([^"]+)"\](.*?)end', mermaid_code, re.S)
    rows = []
    if subgraphs:
        for sg_title, sg_body in subgraphs:
            nodes = re.findall(r'\["([^"]+)"\]', sg_body)
            clean_nodes = [n.replace("<br/>", " · ").replace("<br>", " · ").strip() for n in nodes]
            rows.append((sg_title.replace("<br/>", " ").strip(), " → ".join(clean_nodes)))
    else:
        nodes = re.findall(r'\["([^"]+)"\]', mermaid_code)
        for idx, n in enumerate(nodes, 1):
            parts = [p.strip() for p in re.split(r"<br\s*/?>", n) if p.strip()]
            head = parts[0] if parts else f"단계 {idx}"
            desc = " / ".join(parts[1:]) if len(parts) > 1 else head
            rows.append((head, desc))

    if not rows:
        return "> **[도식 요약]** 본 절의 흐름도는 HTML 서브노트에서 시각 다이어그램으로 제공됩니다.\n"

    tbl = [
        "**[도식 요약] 단계별 프로세스 구조**",
        "",
        "| 단계 / 구분 | 핵심 구성 및 흐름 |",
        "| :--- | :--- |",
    ]
    for col1, col2 in rows:
        tbl.append(f"| **{col1}** | {col2} |")
    tbl.append("")
    return "\n".join(tbl)


def preprocess_markdown(md_text):
    """Clean markdown for high-fidelity Pandoc -> APA7 DOCX conversion."""
    # Fix stray control chars from earlier python string escapes (e.g. \r in \rightarrow, \t in \text)
    md_text = md_text.replace("\r", "\\r")
    # Convert ```mermaid blocks to clean structured tables
    md_text = re.sub(
        r"```mermaid\s*\n(.*?)```",
        lambda m: mermaid_to_markdown_table(m.group(1)),
        md_text,
        flags=re.S,
    )
    # Remove empty comment code fences like ```\n<!-- Figure ... -->\n```
    md_text = re.sub(r"```\s*\n<!--.*?-->\s*\n```", "", md_text, flags=re.S)
    # Remove raw HTML comments
    md_text = re.sub(r"<!--.*?-->", "", md_text, flags=re.S)

    # Convert GitHub-style alerts (> [!IMPORTANT] etc.) into clean APA blockquotes
    alert_map = {
        "IMPORTANT": "**[핵심 중요 사항]**",
        "NOTE": "**[참고 주석]**",
        "TIP": "**[연구 팁]**",
        "WARNING": "**[주의 사항]**",
        "CAUTION": "**[유의 사항]**",
    }
    for key, label in alert_map.items():
        md_text = re.sub(rf"^>\s*\[!{key}\]\s*$", f"> {label}  ", md_text, flags=re.M)
        md_text = re.sub(rf"^>\s*\[!{key}\]\s*", f"> {label} ", md_text, flags=re.M)

    # Replace <br/> or <br> inside table rows with clean separator or semicolon/space
    new_lines = []
    for line in md_text.splitlines():
        if line.lstrip().startswith("|"):
            line = re.sub(r"<br\s*/?>", " / ", line)
        new_lines.append(line)
    md_text = "\n".join(new_lines)

    # Strip the top H1 title + metadata block (already placed on APA7 Cover Page & TOC box)
    # Keep everything starting from the first `---` after metadata, or from `## CHAPTER OUTLINE` / `# 1.`
    m_start = re.search(r"(?m)^(##\s+CHAPTER OUTLINE|#\s+1\.|##\s+1\.)", md_text)
    if m_start:
        body_md = md_text[m_start.start():]
    else:
        body_md = md_text

    # Remove the raw dotted `CHAPTER OUTLINE` section because we generate a clean APA7 TOC page
    body_md = re.sub(
        r"(?ms)^##\s+CHAPTER OUTLINE.*?(?=^---\s*\n|^#\s+1\.|^##\s+1\.)",
        "",
        body_md,
        count=1,
    )
    body_md = re.sub(r"^\s*---\s*\n+", "", body_md)

    # Extract headings for the APA7 TOC page
    toc_entries = []
    for line in body_md.splitlines():
        m = re.match(r"^(#{1,2})\s+(.+)$", line.strip())
        if m:
            lvl = len(m.group(1))
            txt = m.group(2).strip()
            txt = re.sub(r"`\[원문[^\]]*\]`", "", txt).strip()
            txt = txt.replace("**", "")
            toc_entries.append((lvl, txt))

    return body_md, toc_entries


def make_p(text="", style=None, jc=None, before=None, after=None, line=None,
           bold=False, italic=False, sz=None, color=None, page_break=False):
    p = ET.Element(w_tag("p"))
    pPr = ET.SubElement(p, w_tag("pPr"))
    if style:
        ps = ET.SubElement(pPr, w_tag("pStyle"))
        ps.set(w_tag("val"), style)
    if before is not None or after is not None or line is not None:
        sp = ET.SubElement(pPr, w_tag("spacing"))
        if before is not None:
            sp.set(w_tag("before"), str(before))
        if after is not None:
            sp.set(w_tag("after"), str(after))
        if line is not None:
            sp.set(w_tag("line"), str(line))
            sp.set(w_tag("lineRule"), "auto")
    if jc:
        j = ET.SubElement(pPr, w_tag("jc"))
        j.set(w_tag("val"), jc)

    if page_break:
        r = ET.SubElement(p, w_tag("r"))
        br = ET.SubElement(r, w_tag("br"))
        br.set(w_tag("type"), "page")
        return p

    r = ET.SubElement(p, w_tag("r"))
    rPr = ET.SubElement(r, w_tag("rPr"))
    if bold:
        ET.SubElement(rPr, w_tag("b"))
        ET.SubElement(rPr, w_tag("bCs"))
    if italic:
        ET.SubElement(rPr, w_tag("i"))
        ET.SubElement(rPr, w_tag("iCs"))
    if color:
        c = ET.SubElement(rPr, w_tag("color"))
        c.set(w_tag("val"), color)
    if sz:
        s1 = ET.SubElement(rPr, w_tag("sz"))
        s1.set(w_tag("val"), str(sz))
        s2 = ET.SubElement(rPr, w_tag("szCs"))
        s2.set(w_tag("val"), str(sz))
    t = ET.SubElement(r, w_tag("t"))
    t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
    t.text = text
    return p


def build_cover_and_toc(meta, toc_entries):
    """Build APA 7th Cover Page + TOC Page matching Safety Culture APA7 template."""
    elems = []
    # Cover Page
    elems.append(make_p("Social Network Analysis (SNA) 서브노트", jc="center", before=1400, after=160, line=320, bold=True, sz=36, color="111111"))
    elems.append(make_p(meta["title_ko"], jc="center", before=0, after=140, line=320, bold=True, sz=26, color="2B5C8F"))
    if meta["title_en"]:
        elems.append(make_p(meta["cover_subtitle"], jc="center", before=0, after=360, line=300, italic=True, sz=22, color="475569"))

    elems.append(make_p("Department of Disaster and Emergency Management", style="BodyText", jc="center", before=360, after=0, line=440, sz=24))
    elems.append(make_p("재난관리학박사과정 (Doctor of Philosophy in Disaster and Emergency Management)", style="BodyText", jc="center", before=0, after=0, line=440, sz=22))
    elems.append(make_p("저자: 강석균 (Seokgyun Kang), 학번: 2678125", style="BodyText", jc="center", before=0, after=0, line=440, sz=22))
    elems.append(make_p("작성 기준: APA 제7판 (American Psychological Association, 7th ed.)", style="BodyText", jc="center", before=0, after=0, line=440, sz=21))
    elems.append(make_p("2026년 12월", style="BodyText", jc="center", before=0, after=300, line=440, sz=22))

    if meta["author"]:
        elems.append(make_p(f"원전 장 저자: {meta['author']}", style="BodyText", jc="center", before=120, after=60, line=320, sz=19, color="374151"))
    src_line = meta["source"] if meta["source"] else "Social Network Analysis of Disaster Response, Recovery, and Adaptation (Elsevier, 2017)"
    if meta["doi"]:
        src_line += f" · DOI: {meta['doi']}"
    elems.append(make_p(src_line, style="BodyText", jc="center", before=0, after=60, line=320, sz=19, color="374151"))
    elems.append(make_p("원전 교재: Jones, E. C., & Faas, A. J. (Eds.). (2017). Social Network Analysis of Disaster Response, Recovery, and Adaptation. Elsevier.", style="BodyText", jc="center", before=0, after=0, line=320, sz=19, color="374151"))
    elems.append(make_p(page_break=True))

    # TOC Page
    elems.append(make_p("목차 (Table of Contents)", style="Heading1"))
    summary_text = f"대상 장: {meta['title_ko']} | 원전: {meta['cover_subtitle']}"
    elems.append(make_p(summary_text, style="BlockText", sz=20, color="1F2937"))
    for lvl, txt in toc_entries:
        prefix = "    " if lvl == 2 else ""
        elems.append(make_p(f"{prefix}{txt}", style="Compact", before=0, after=55, line=280, bold=(lvl == 1), sz=20 if lvl == 1 else 19, color="111111" if lvl == 1 else "374151"))
    elems.append(make_p(page_break=True))
    return elems


def style_apa7_tables(body):
    """Apply exact APA 7th three-line table styling from Safety Culture template."""
    for tbl in body.iter(w_tag("tbl")):
        tblPr = tbl.find(w_tag("tblPr"))
        if tblPr is None:
            tblPr = ET.Element(w_tag("tblPr"))
            tbl.insert(0, tblPr)

        # Full APA text width: 9026 dxa (A4 11906 - 2*1440 margins)
        tblW = tblPr.find(w_tag("tblW"))
        if tblW is None:
            tblW = ET.SubElement(tblPr, w_tag("tblW"))
        tblW.set(w_tag("w"), "9026")
        tblW.set(w_tag("type"), "dxa")

        tblLayout = tblPr.find(w_tag("tblLayout"))
        if tblLayout is None:
            tblLayout = ET.SubElement(tblPr, w_tag("tblLayout"))
        tblLayout.set(w_tag("type"), "autofit")

        # APA 7th Borders (top/bottom thick #111111, subtle insideH #DCE2E8, no vertical lines)
        old_bdr = tblPr.find(w_tag("tblBorders"))
        if old_bdr is not None:
            tblPr.remove(old_bdr)
        tblBorders = ET.SubElement(tblPr, w_tag("tblBorders"))
        for b_name, b_val, b_sz, b_clr in [
            ("top", "single", "12", "111111"),
            ("bottom", "single", "12", "111111"),
            ("left", "none", "0", "auto"),
            ("right", "none", "0", "auto"),
            ("insideV", "none", "0", "auto"),
            ("insideH", "single", "4", "DCE2E8"),
        ]:
            b_el = ET.SubElement(tblBorders, w_tag(b_name))
            b_el.set(w_tag("val"), b_val)
            b_el.set(w_tag("sz"), b_sz)
            b_el.set(w_tag("space"), "0")
            b_el.set(w_tag("color"), b_clr)

        # Cell padding
        old_mar = tblPr.find(w_tag("tblCellMar"))
        if old_mar is not None:
            tblPr.remove(old_mar)
        tblCellMar = ET.SubElement(tblPr, w_tag("tblCellMar"))
        for side, val in [("top", "72"), ("bottom", "72"), ("left", "96"), ("right", "96")]:
            m_el = ET.SubElement(tblCellMar, w_tag(side))
            m_el.set(w_tag("w"), val)
            m_el.set(w_tag("type"), "dxa")

        rows = tbl.findall(w_tag("tr"))
        for r_idx, tr in enumerate(rows):
            trPr = tr.find(w_tag("trPr"))
            if trPr is None:
                trPr = ET.Element(w_tag("trPr"))
                tr.insert(0, trPr)
            if r_idx == 0 and trPr.find(w_tag("tblHeader")) is None:
                ET.SubElement(trPr, w_tag("tblHeader"))
            # Prevent ugly row splits across pages where possible
            if trPr.find(w_tag("cantSplit")) is None:
                ET.SubElement(trPr, w_tag("cantSplit"))

            for tc in tr.findall(w_tag("tc")):
                tcPr = tc.find(w_tag("tcPr"))
                if tcPr is None:
                    tcPr = ET.Element(w_tag("tcPr"))
                    tc.insert(0, tcPr)

                # Clear existing tcBorders / shd
                for tag_name in ("tcBorders", "shd"):
                    old = tcPr.find(w_tag(tag_name))
                    if old is not None:
                        tcPr.remove(old)

                tcBorders = ET.SubElement(tcPr, w_tag("tcBorders"))
                for side in ("left", "right"):
                    s_el = ET.SubElement(tcBorders, w_tag(side))
                    s_el.set(w_tag("val"), "none")

                if r_idx == 0:
                    btm = ET.SubElement(tcBorders, w_tag("bottom"))
                    btm.set(w_tag("val"), "single")
                    btm.set(w_tag("sz"), "8")
                    btm.set(w_tag("space"), "0")
                    btm.set(w_tag("color"), "111111")

                    shd = ET.SubElement(tcPr, w_tag("shd"))
                    shd.set(w_tag("val"), "clear")
                    shd.set(w_tag("color"), "auto")
                    shd.set(w_tag("fill"), "F3F5F8")

                # Compact 9.5pt (19 half-pt) typography inside tables
                for p in tc.findall(w_tag("p")):
                    pPr = p.find(w_tag("pPr"))
                    if pPr is None:
                        pPr = ET.Element(w_tag("pPr"))
                        p.insert(0, pPr)
                    sp = pPr.find(w_tag("spacing"))
                    if sp is None:
                        sp = ET.SubElement(pPr, w_tag("spacing"))
                    sp.set(w_tag("before"), "20")
                    sp.set(w_tag("after"), "20")
                    sp.set(w_tag("line"), "260")
                    sp.set(w_tag("lineRule"), "auto")

                for r in tc.iter(w_tag("r")):
                    rPr = r.find(w_tag("rPr"))
                    if rPr is None:
                        rPr = ET.Element(w_tag("rPr"))
                        r.insert(0, rPr)
                    for sz_tag in ("sz", "szCs"):
                        sz_el = rPr.find(w_tag(sz_tag))
                        if sz_el is None:
                            sz_el = ET.SubElement(rPr, w_tag(sz_tag))
                        sz_el.set(w_tag("val"), "19")
                    if r_idx == 0:
                        if rPr.find(w_tag("b")) is None:
                            ET.SubElement(rPr, w_tag("b"))
                        clr = rPr.find(w_tag("color"))
                        if clr is None:
                            clr = ET.SubElement(rPr, w_tag("color"))
                        clr.set(w_tag("val"), "111111")


def make_clean_reference_docx(src_ref, dst_ref):
    """Copy APA7 reference docx without embedded Safety Culture media files."""
    with zipfile.ZipFile(src_ref, "r") as zin, zipfile.ZipFile(dst_ref, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            if item.filename.startswith("word/media/"):
                continue
            zout.writestr(item, zin.read(item.filename))


def convert_chapter(ch_num, clean_ref_docx):
    md_path = os.path.join(SUBNOTE_DIR, f"chapter{ch_num}-subnote.md")
    out_docx = os.path.join(SUBNOTE_DIR, f"Chapter{ch_num:02d}_SNA_서브노트_APA7.docx")

    with open(md_path, "r", encoding="utf-8") as f:
        raw_md = f.read()

    meta = parse_chapter_meta(raw_md, ch_num)
    body_md, toc_entries = preprocess_markdown(raw_md)

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp_md = os.path.join(tmpdir, f"ch{ch_num}.md")
        tmp_docx = os.path.join(tmpdir, f"ch{ch_num}.docx")
        extract_dir = os.path.join(tmpdir, "unpacked")

        with open(tmp_md, "w", encoding="utf-8") as f:
            f.write(body_md)

        cmd = [
            "pandoc",
            tmp_md,
            "-f", "markdown+pipe_tables+footnotes+tex_math_dollars+raw_html",
            "-t", "docx",
            f"--reference-doc={clean_ref_docx}",
            f"--resource-path={SUBNOTE_DIR}",
            "-o", tmp_docx,
        ]
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode != 0:
            raise RuntimeError(f"Pandoc failed for Ch.{ch_num}:\n{res.stderr}")

        with zipfile.ZipFile(tmp_docx, "r") as zf:
            zf.extractall(extract_dir)

        doc_xml_path = os.path.join(extract_dir, "word", "document.xml")
        tree = ET.parse(doc_xml_path)
        root = tree.getroot()
        body = root.find(w_tag("body"))

        # Insert Cover Page & TOC Page at the very beginning of body
        cover_elems = build_cover_and_toc(meta, toc_entries)
        for idx, el in enumerate(cover_elems):
            body.insert(idx, el)

        # Style all tables in APA 7th format
        style_apa7_tables(body)

        # Ensure images fit cleanly within A4 1-inch margins (max width 9026 dxa = 5731510 EMU)
        max_cx = 5600000  # ~6.12 inches
        for extent in root.iter("{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}extent"):
            cx = int(extent.attrib.get("cx", "0"))
            cy = int(extent.attrib.get("cy", "0"))
            if cx > max_cx and cx > 0:
                ratio = max_cx / cx
                extent.set("cx", str(max_cx))
                extent.set("cy", str(int(cy * ratio)))

        tree.write(doc_xml_path, xml_declaration=True, encoding="utf-8")

        # Repack DOCX
        with zipfile.ZipFile(out_docx, "w", zipfile.ZIP_DEFLATED) as zf:
            for rdir, dirs, files in os.walk(extract_dir):
                for file in files:
                    full_p = os.path.join(rdir, file)
                    rel_p = os.path.relpath(full_p, extract_dir)
                    zf.write(full_p, rel_p)

    size_kb = os.path.getsize(out_docx) / 1024
    print(f"OK Ch.{ch_num:02d} -> {os.path.basename(out_docx)} ({size_kb:.1f} KB, TOC={len(toc_entries)})")


if __name__ == "__main__":
    print(f"Using APA7 reference template: {os.path.basename(REF_DOCX)}")
    with tempfile.TemporaryDirectory() as ref_tmp:
        clean_ref = os.path.join(ref_tmp, "clean_apa7_ref.docx")
        make_clean_reference_docx(REF_DOCX, clean_ref)
        for ch in CHAPTERS:
            convert_chapter(ch, clean_ref)
    print(f"\nCompleted all {len(CHAPTERS)} chapters!")
