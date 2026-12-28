import uharfbuzz as hb, json
F='/home/claude/work/g/fonts/Bold.ttf'
face=hb.Face(hb.Blob.from_file_path(F));font=hb.Font(face)
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.recordingPen import RecordingPen
t=TTFont(F);gs=t.getGlyphSet()
try:
    from pathops import Path,simplify
except Exception: Path=None
def word(s):
    b=hb.Buffer();b.add_str(s);b.guess_segment_properties();hb.shape(font,b)
    x=0;P=Path() if Path else None;pen=SVGPathPen(gs,ntos=lambda v:str(round(v)));rec=RecordingPen()
    for i,p in zip(b.glyph_infos,b.glyph_positions):
        n=font.glyph_to_string(i.codepoint)
        gs[n].draw(TransformPen(P.getPen(glyphSet=gs) if P is not None else rec,(1,0,0,-1,x+p.x_offset,-p.y_offset)));x+=p.x_advance
    if P is not None: P.simplify();P.draw(rec)
    rec.replay(pen);pts=[]
    for op,a in rec.value:
        if op in('moveTo','lineTo','qCurveTo','curveTo') and a[-1]: pts.append([round(v) for v in a[-1]])
    return dict(d=pen.getCommands(),w=round(x),p=pts)
A,B=word('رسمتك'),word('فيكتور')
print(Path is not None,A['w'],B['w'],len(A['d']),len(B['d']),len(B['p']))
json.dump([A,B],open('title.json','w'))
