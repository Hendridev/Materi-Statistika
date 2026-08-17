"""
pptx_engine.py
A dependency-free PPTX builder with rich formatting:
- colored title bars, section dividers, callout boxes, code blocks
- per-run font/size/color/bold/italic
- Unicode math typography + monospace matrices
PPTX = ZIP of XML parts (Open XML). No external libraries required.
"""
import zipfile
from xml.sax.saxutils import escape

EMU = 914400  # per inch
SLIDE_W = 12192000  # 13.333 in (16:9)
SLIDE_H = 6858000   # 7.5 in

# ---- Palette ----
NAVY   = "1F3864"
NAVY2  = "2E5090"
GOLD   = "E8A33D"
MATH   = "1A4D4D"
INK    = "222222"
GREY   = "555555"
LIGHT  = "EEF3F8"
BOXLN  = "9DB8D2"
CODEBG = "1E1E2E"
CODEFG = "E6E6E6"
CODEKW = "6BB0FF"
WHITE  = "FFFFFF"
GREEN  = "2E7D32"
REDC   = "B03A2E"


def IN(x):
    return int(round(x * EMU))


# =========================================================
# Paragraph / run helpers  (authoring API)
# =========================================================
def run(t, sz=18, b=False, i=False, color=INK, font="Calibri"):
    return {"t": t, "sz": sz, "b": b, "i": i, "color": color, "font": font}


def para(runs, algn="l", marL=0, indent=0, bullet=None, spcBef=6, spcAft=0):
    if isinstance(runs, dict):
        runs = [runs]
    return {"runs": runs, "algn": algn, "marL": marL, "indent": indent,
            "bullet": bullet, "spcBef": spcBef, "spcAft": spcAft}


# high-level shortcuts -----------------------------------
def H(text, color=NAVY, sz=20):
    """Sub-heading inside a slide."""
    return para(run(text, sz=sz, b=True, color=color), spcBef=10)


def B(text, level=0, sz=17, color=INK):
    """Bullet point."""
    marL = 274320 + level * 342900
    return para(run(text, sz=sz, color=color), marL=marL, indent=-274320,
                bullet="•", spcBef=5)


def P(text, sz=17, color=INK, b=False, i=False, algn="l"):
    return para(run(text, sz=sz, color=color, b=b, i=i), algn=algn,
                bullet="none", spcBef=5)


def M(text, sz=20, color=MATH):
    """Centered math line (Unicode typography, Cambria Math)."""
    return para(run(text, sz=sz, color=color, font="Cambria Math", b=False),
                algn="ctr", bullet="none", spcBef=8)


def ML(text, sz=19, color=MATH):
    """Left math line."""
    return para(run(text, sz=sz, color=color, font="Cambria Math"),
                algn="l", bullet="none", spcBef=6, marL=228600)


def MONO(text, sz=15, color=INK):
    """Monospace line (matrices, aligned tables)."""
    return para(run(text, sz=sz, color=color, font="Consolas"),
                algn="l", bullet="none", spcBef=2, marL=228600)


def MONOC(text, sz=15, color=INK):
    """Centered monospace line."""
    return para(run(text, sz=sz, color=color, font="Consolas"),
                algn="ctr", bullet="none", spcBef=2)


def STEP(n, text, sz=17):
    return para([run(f"  Langkah {n}:  ", sz=sz, b=True, color=GOLD),
                 run(text, sz=sz, color=INK)], bullet="none", spcBef=8)


def NOTE(text, sz=15):
    return para([run("★  ", sz=sz, b=True, color=GOLD),
                 run(text, sz=sz, i=True, color=GREY)], bullet="none", spcBef=8)


def SPACER(pts=6):
    return para(run("", sz=pts), bullet="none", spcBef=0)


# =========================================================
# Builder
# =========================================================
class Deck:
    def __init__(self, footer=""):
        self.slides = []
        self.footer = footer

    # ---- slide authoring ----
    def title_slide(self, title_lines, subtitle_lines):
        self.slides.append({"kind": "title", "title_lines": title_lines,
                            "subtitle_lines": subtitle_lines})

    def section(self, number, title):
        self.slides.append({"kind": "section", "number": number, "title": title})

    def content(self, title, paragraphs, subtitle=None):
        self.slides.append({"kind": "content", "title": title,
                            "subtitle": subtitle, "paras": paragraphs})

    def boxed(self, title, paragraphs, box_title=None, box_paras=None):
        """Content slide with a highlighted callout box at the bottom."""
        self.slides.append({"kind": "boxed", "title": title, "paras": paragraphs,
                            "box_title": box_title, "box_paras": box_paras or []})

    def code(self, title, intro_paras, code_lines, note_paras=None):
        self.slides.append({"kind": "code", "title": title,
                            "intro": intro_paras or [], "code": code_lines,
                            "note": note_paras or []})

    # ---- rendering primitives ----
    def _runs_xml(self, runs):
        out = []
        for r in runs:
            b = ' b="1"' if r["b"] else ""
            i = ' i="1"' if r["i"] else ""
            out.append(
                f'<a:r><a:rPr lang="id-ID" sz="{int(r["sz"]*100)}"{b}{i} dirty="0">'
                f'<a:solidFill><a:srgbClr val="{r["color"]}"/></a:solidFill>'
                f'<a:latin typeface="{r["font"]}"/><a:cs typeface="{r["font"]}"/></a:rPr>'
                f'<a:t>{escape(r["t"])}</a:t></a:r>'
            )
        return "".join(out)

    def _para_xml(self, pr):
        if pr["bullet"] == "none":
            bxml = "<a:buNone/>"
        elif pr["bullet"]:
            bxml = (f'<a:buFont typeface="Arial"/>'
                    f'<a:buChar char="{escape(pr["bullet"])}"/>')
        else:
            bxml = ""
        spc = f'<a:spcBef><a:spcPts val="{int(pr["spcBef"]*100)}"/></a:spcBef>'
        if pr.get("spcAft"):
            spc += f'<a:spcAft><a:spcPts val="{int(pr["spcAft"]*100)}"/></a:spcAft>'
        ppr = (f'<a:pPr marL="{pr["marL"]}" indent="{pr["indent"]}" '
               f'algn="{pr["algn"]}">{spc}{bxml}</a:pPr>')
        runs = self._runs_xml(pr["runs"]) or '<a:endParaRPr lang="id-ID"/>'
        return f"<a:p>{ppr}{runs}</a:p>"

    def _txbox(self, sid, name, x, y, cx, cy, paras, anchor="t", wrap=True):
        body = "".join(self._para_xml(p) for p in paras)
        wrapattr = 'wrap="square"' if wrap else 'wrap="none"'
        return f'''<p:sp>
<p:nvSpPr><p:cNvPr id="{sid}" name="{name}"/><p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr><p:nvPr/></p:nvSpPr>
<p:spPr><a:xfrm><a:off x="{x}" y="{y}"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm>
<a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/></p:spPr>
<p:txBody><a:bodyPr {wrapattr} anchor="{anchor}" lIns="45720" tIns="27432" rIns="45720" bIns="27432"><a:normAutofit/></a:bodyPr><a:lstStyle/>{body}</p:txBody>
</p:sp>'''

    def _rect(self, sid, name, x, y, cx, cy, fill, line=None, round_=False):
        prst = "roundRect" if round_ else "rect"
        ln = ""
        if line:
            ln = f'<a:ln w="12700"><a:solidFill><a:srgbClr val="{line}"/></a:solidFill></a:ln>'
        return f'''<p:sp>
<p:nvSpPr><p:cNvPr id="{sid}" name="{name}"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>
<p:spPr><a:xfrm><a:off x="{x}" y="{y}"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm>
<a:prstGeom prst="{prst}"><a:avLst/></a:prstGeom>
<a:solidFill><a:srgbClr val="{fill}"/></a:solidFill>{ln}</p:spPr>
<p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:endParaRPr lang="id-ID"/></a:p></p:txBody>
</p:sp>'''

    def _footer_xml(self, sid, dark=False):
        color = "AABBD0" if dark else "9AA6B2"
        return self._txbox(sid, "Footer", IN(0.4), IN(7.05), IN(12.5), IN(0.35),
                           [para(run(self.footer, sz=10, color=color), algn="l",
                                 bullet="none", spcBef=0)], anchor="ctr")

    def _slide_xml(self, s):
        shapes = []
        sid = 10

        if s["kind"] == "title":
            bg = f'<p:bg><p:bgPr><a:solidFill><a:srgbClr val="{NAVY}"/></a:solidFill><a:effectLst/></p:bgPr></p:bg>'
            shapes.append(self._rect(sid, "band", 0, IN(2.55), SLIDE_W, IN(0.06), GOLD)); sid += 1
            truns = [para(run(t, sz=40 if idx == 0 else 30, b=True, color=WHITE,
                              font="Calibri Light"), algn="ctr", bullet="none", spcBef=6)
                     for idx, t in enumerate(s["title_lines"])]
            shapes.append(self._txbox(sid, "Title", IN(0.8), IN(0.9), IN(11.7), IN(1.6),
                                     truns, anchor="b")); sid += 1
            sruns = [para(run(t, sz=18, color="D6E0EE"), algn="ctr", bullet="none",
                          spcBef=8) for t in s["subtitle_lines"]]
            shapes.append(self._txbox(sid, "Subtitle", IN(0.8), IN(2.9), IN(11.7), IN(2.0),
                                     sruns, anchor="t")); sid += 1
            return self._wrap_slide(shapes, bg=bg)

        if s["kind"] == "section":
            bg = f'<p:bg><p:bgPr><a:solidFill><a:srgbClr val="{NAVY}"/></a:solidFill><a:effectLst/></p:bgPr></p:bg>'
            shapes.append(self._txbox(sid, "Num", IN(0.9), IN(2.2), IN(3.0), IN(2.2),
                                     [para(run(s["number"], sz=110, b=True, color=GOLD,
                                              font="Calibri Light"), algn="l", bullet="none",
                                           spcBef=0)], anchor="ctr")); sid += 1
            shapes.append(self._rect(sid, "vline", IN(4.05), IN(2.35), IN(0.05), IN(2.0), GOLD)); sid += 1
            shapes.append(self._txbox(sid, "SecTitle", IN(4.4), IN(2.2), IN(8.0), IN(2.2),
                                     [para(run(s["title"], sz=32, b=True, color=WHITE,
                                              font="Calibri Light"), algn="l", bullet="none",
                                           spcBef=0)], anchor="ctr")); sid += 1
            return self._wrap_slide(shapes, bg=bg)

        # content / boxed / code share a title bar
        shapes.append(self._rect(sid, "TitleBar", 0, 0, SLIDE_W, IN(1.0), NAVY)); sid += 1
        shapes.append(self._rect(sid, "accent", 0, IN(1.0), SLIDE_W, IN(0.05), GOLD)); sid += 1
        title_paras = [para(run(s["title"], sz=25, b=True, color=WHITE,
                                font="Calibri Light"), algn="l", bullet="none", spcBef=0)]
        if s.get("subtitle"):
            title_paras.append(para(run(s["subtitle"], sz=13, color="C7D2E2", i=True),
                                    algn="l", bullet="none", spcBef=2))
        shapes.append(self._txbox(sid, "Title", IN(0.5), IN(0.08), IN(12.3), IN(0.9),
                                 title_paras, anchor="ctr")); sid += 1

        if s["kind"] == "content":
            shapes.append(self._txbox(sid, "Body", IN(0.5), IN(1.2), IN(12.2), IN(5.6),
                                     s["paras"], anchor="t")); sid += 1
            shapes.append(self._footer_xml(sid)); sid += 1

        elif s["kind"] == "boxed":
            shapes.append(self._txbox(sid, "Body", IN(0.5), IN(1.2), IN(12.2), IN(3.6),
                                     s["paras"], anchor="t")); sid += 1
            by = IN(4.95)
            bh = IN(1.9)
            shapes.append(self._rect(sid, "callout", IN(0.5), by, IN(12.2), bh, LIGHT,
                                     line=BOXLN, round_=True)); sid += 1
            bpara = []
            if s["box_title"]:
                bpara.append(para(run(s["box_title"], sz=16, b=True, color=NAVY),
                                  bullet="none", spcBef=2))
            bpara.extend(s["box_paras"])
            shapes.append(self._txbox(sid, "BoxTxt", IN(0.8), by + IN(0.05), IN(11.6),
                                     bh - IN(0.1), bpara, anchor="ctr")); sid += 1
            shapes.append(self._footer_xml(sid)); sid += 1

        elif s["kind"] == "code":
            y = IN(1.2)
            if s["intro"]:
                shapes.append(self._txbox(sid, "Intro", IN(0.5), y, IN(12.2), IN(1.1),
                                         s["intro"], anchor="t")); sid += 1
                y = IN(2.15)
            note_h = IN(1.0) if s["note"] else 0
            code_h = IN(6.7) - y - note_h
            shapes.append(self._rect(sid, "codebg", IN(0.5), y, IN(12.2), code_h, CODEBG,
                                     round_=True)); sid += 1
            cpar = []
            for ln in s["code"]:
                cpar.append(self._code_line(ln))
            shapes.append(self._txbox(sid, "Code", IN(0.75), y + IN(0.12), IN(11.7),
                                     code_h - IN(0.24), cpar, anchor="t")); sid += 1
            if s["note"]:
                shapes.append(self._txbox(sid, "Note", IN(0.5), y + code_h + IN(0.05),
                                         IN(12.2), note_h, s["note"], anchor="t")); sid += 1
            shapes.append(self._footer_xml(sid, dark=False)); sid += 1

        return self._wrap_slide(shapes)

    def _code_line(self, ln):
        # crude syntax coloring
        stripped = ln.lstrip()
        color = CODEFG
        if stripped.startswith("#"):
            color = "7FB37F"  # comment green
        return para(run(ln if ln else " ", sz=13, color=color, font="Consolas"),
                    algn="l", bullet="none", spcBef=1)

    def _wrap_slide(self, shapes, bg=""):
        sp = "\n".join(shapes)
        return f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
<p:cSld>{bg}<p:spTree>
<p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>
<p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>
{sp}
</p:spTree></p:cSld>
<p:clrMapOvr><a:overrideClrMapping bg1="lt1" tx1="dk1" bg2="lt2" tx2="dk2" accent1="accent1" accent2="accent2" accent3="accent3" accent4="accent4" accent5="accent5" accent6="accent6" hlink="hlink" folHlink="folHlink"/></p:clrMapOvr>
</p:sld>'''

    # ---- packaging ----
    def save(self, path):
        n = len(self.slides)
        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr("[Content_Types].xml", self._ct(n))
            z.writestr("_rels/.rels", self._root_rels())
            z.writestr("ppt/presentation.xml", self._pres(n))
            z.writestr("ppt/_rels/presentation.xml.rels", self._pres_rels(n))
            z.writestr("ppt/slideMasters/slideMaster1.xml", self._master())
            z.writestr("ppt/slideMasters/_rels/slideMaster1.xml.rels", self._master_rels())
            z.writestr("ppt/slideLayouts/slideLayout1.xml", self._layout())
            z.writestr("ppt/slideLayouts/_rels/slideLayout1.xml.rels", self._layout_rels())
            z.writestr("ppt/theme/theme1.xml", self._theme())
            for i, s in enumerate(self.slides, 1):
                z.writestr(f"ppt/slides/slide{i}.xml", self._slide_xml(s))
                z.writestr(f"ppt/slides/_rels/slide{i}.xml.rels", self._slide_rels())
            z.writestr("docProps/app.xml", f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties"><Application>Kiro</Application><Slides>{n}</Slides></Properties>')
            z.writestr("docProps/core.xml", '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:title>Pemodelan Statistika</dc:title><dc:creator>ITS Sains Data</dc:creator></cp:coreProperties>')

    def _ct(self, n):
        ov = "".join(f'<Override PartName="/ppt/slides/slide{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/>' for i in range(1, n + 1))
        return f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
<Default Extension="xml" ContentType="application/xml"/>
<Override PartName="/ppt/presentation.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"/>
<Override PartName="/ppt/slideMasters/slideMaster1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideMaster+xml"/>
<Override PartName="/ppt/slideLayouts/slideLayout1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideLayout+xml"/>
<Override PartName="/ppt/theme/theme1.xml" ContentType="application/vnd.openxmlformats-officedocument.theme+xml"/>
{ov}
<Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>
<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>
</Types>'''

    def _root_rels(self):
        return '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="ppt/presentation.xml"/>
<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties" Target="docProps/app.xml"/>
<Relationship Id="rId3" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>
</Relationships>'''

    def _pres(self, n):
        ids = "".join(f'<p:sldId id="{255+i}" r:id="rId{i+1}"/>' for i in range(1, n + 1))
        return f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:presentation xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
<p:sldMasterIdLst><p:sldMasterId id="2147483648" r:id="rIdM"/></p:sldMasterIdLst>
<p:sldIdLst>{ids}</p:sldIdLst>
<p:sldSz cx="{SLIDE_W}" cy="{SLIDE_H}"/><p:notesSz cx="6858000" cy="9144000"/>
</p:presentation>'''

    def _pres_rels(self, n):
        rels = "".join(f'<Relationship Id="rId{i+1}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide" Target="slides/slide{i}.xml"/>' for i in range(1, n + 1))
        return f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rIdM" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="slideMasters/slideMaster1.xml"/>
<Relationship Id="rIdT" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="theme/theme1.xml"/>
{rels}
</Relationships>'''

    def _master(self):
        return '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sldMaster xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
<p:cSld><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>
<p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr></p:spTree></p:cSld>
<p:clrMap bg1="lt1" tx1="dk1" bg2="lt2" tx2="dk2" accent1="accent1" accent2="accent2" accent3="accent3" accent4="accent4" accent5="accent5" accent6="accent6" hlink="hlink" folHlink="folHlink"/>
<p:sldLayoutIdLst><p:sldLayoutId id="2147483649" r:id="rId1"/></p:sldLayoutIdLst>
</p:sldMaster>'''

    def _master_rels(self):
        return '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>
<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="../theme/theme1.xml"/>
</Relationships>'''

    def _layout(self):
        return '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sldLayout xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" type="blank" preserve="1">
<p:cSld name="Blank"><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>
<p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr></p:spTree></p:cSld>
<p:clrMapOvr><a:overrideClrMapping bg1="lt1" tx1="dk1" bg2="lt2" tx2="dk2" accent1="accent1" accent2="accent2" accent3="accent3" accent4="accent4" accent5="accent5" accent6="accent6" hlink="hlink" folHlink="folHlink"/></p:clrMapOvr>
</p:sldLayout>'''

    def _layout_rels(self):
        return '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="../slideMasters/slideMaster1.xml"/>
</Relationships>'''

    def _slide_rels(self):
        return '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>
</Relationships>'''

    def _theme(self):
        return '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<a:theme xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" name="Theme">
<a:themeElements>
<a:clrScheme name="Office"><a:dk1><a:sysClr val="windowText" lastClr="000000"/></a:dk1><a:lt1><a:sysClr val="window" lastClr="FFFFFF"/></a:lt1><a:dk2><a:srgbClr val="1F3864"/></a:dk2><a:lt2><a:srgbClr val="EEECE1"/></a:lt2><a:accent1><a:srgbClr val="1F3864"/></a:accent1><a:accent2><a:srgbClr val="E8A33D"/></a:accent2><a:accent3><a:srgbClr val="9BBB59"/></a:accent3><a:accent4><a:srgbClr val="8064A2"/></a:accent4><a:accent5><a:srgbClr val="4BACC6"/></a:accent5><a:accent6><a:srgbClr val="F79646"/></a:accent6><a:hlink><a:srgbClr val="0000FF"/></a:hlink><a:folHlink><a:srgbClr val="800080"/></a:folHlink></a:clrScheme>
<a:fontScheme name="Office"><a:majorFont><a:latin typeface="Calibri Light"/><a:ea typeface=""/><a:cs typeface=""/></a:majorFont><a:minorFont><a:latin typeface="Calibri"/><a:ea typeface=""/><a:cs typeface=""/></a:minorFont></a:fontScheme>
<a:fmtScheme name="Office">
<a:fillStyleLst><a:solidFill><a:schemeClr val="phClr"/></a:solidFill><a:solidFill><a:schemeClr val="phClr"/></a:solidFill><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:fillStyleLst>
<a:lnStyleLst><a:ln w="9525"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln><a:ln w="9525"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln><a:ln w="9525"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln></a:lnStyleLst>
<a:effectStyleLst><a:effectStyle><a:effectLst/></a:effectStyle><a:effectStyle><a:effectLst/></a:effectStyle><a:effectStyle><a:effectLst/></a:effectStyle></a:effectStyleLst>
<a:bgFillStyleLst><a:solidFill><a:schemeClr val="phClr"/></a:solidFill><a:solidFill><a:schemeClr val="phClr"/></a:solidFill><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:bgFillStyleLst>
</a:fmtScheme>
</a:themeElements>
</a:theme>'''
