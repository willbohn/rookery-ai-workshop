"""Build the offline deck. Use actual game captures, cropped only where indicated."""
import json
from pathlib import Path
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.util import Inches as I, Pt
root=Path(__file__).resolve().parent.parent
p=Presentation();p.slide_width=I(13.33);p.slide_height=I(7.5)
p.core_properties.author='Rookery workshop';p.core_properties.title='It’s Just a Config Change: Automating Game Workflow Checks with Codex'
ink='173C43';paper='FFF4DD';gold='F8CD81';mint='C7E7D2';white='FFFFFF'
def box(x,y,w,h,c):
    a=s.shapes.add_shape(MSO_SHAPE.RECTANGLE,I(x),I(y),I(w),I(h));a.fill.solid();a.fill.fore_color.rgb=RGBColor.from_string(c);a.line.fill.background()
def text(x,y,w,h,value,size,c=ink,b=False,font='Liberation Sans'):
    a=s.shapes.add_textbox(I(x),I(y),I(w),I(h));t=a.text_frame;t.word_wrap=True;t.margin_top=t.margin_bottom=t.margin_left=t.margin_right=0
    para=t.paragraphs[0];para.text=value;para.font.name=font;para.font.size=Pt(size);para.font.bold=b;para.font.color.rgb=RGBColor.from_string(c)
def shot(name,x,y,w,h,top: float=0.0,bottom: float=0.0):
    pic=s.shapes.add_picture(str(root/f'evidence/game/{name}.png'),I(x),I(y),I(w),I(h));pic.crop_top=top;pic.crop_bottom=bottom

def rule(i,label):text(.58,.3,11.7,.34,label,15,gold,True);text(12.26,.3,.65,.3,f'{i:02}',15,gold,True)
for i,(tag,title,desc,layout,data) in enumerate(json.loads((root/'deck/slides.json').read_text()),1):
    s=p.slides.add_slide(p.slide_layouts[6]);s.background.fill.solid();s.background.fill.fore_color.rgb=RGBColor.from_string(ink);rule(i,tag)
    if layout=='hero':
        shot(data[0],8.66,.77,3.60,6.48);text(.62,1.23,7.65,2.15,title,43,paper,True);text(.65,3.5,7.25,1.9,desc,26,gold,True);text(.65,5.75,7.25,1.15,data[1],20,paper)
    elif layout=='duel':
        text(.6,.9,5.35,2,title,33,paper,True);text(.63,3.0,5.17,2.7,desc,23,paper);text(.65,5.95,5.0,1,data[4],19,gold,True)
        for j in range(2):
            x=6.1+3.42*j;text(x,.82,3.25,.45,data[j*2+1],16,gold,True);shot(data[j*2],x,1.33,3.23,5.814)
    elif layout=='zoom':
        text(.6,.8,12,.9,title,32,paper,True);text(.64,1.8,12,1.06,desc,22,paper)
        for j in range(2):
            x=.65+6.17*j;text(x,3.08,5.9,.42,data[2*j+1],17,gold,True);shot(data[2*j],x,3.66,5.81,3.14,.619,.081)
    else:
        text(.62,.87,12.0,1.28,title,36,paper,True);text(.65,2.27,11.95,1.41,desc,23,paper)
        if layout in ('pair','flow'):
            n=len(data)//2;w=12.1/n
            for j in range(n):
                x=.62+j*w;box(x,4.02,w-.14,2.76,[mint,gold,'FAC6A8'][j]);text(x+.19,4.29,w-.53,.63,data[2*j],17,ink,True);text(x+.19,5.06,w-.54,1.45,data[2*j+1],21)
        elif layout=='quote':
            box(.62,3.82,12.08,2.14,mint);text(.88,4.05,11.5,1.72,data[0],24,ink,True);text(.66,6.22,11.6,.85,data[1],18,paper)
        else:
            text(.68,3.77,12,.58,data[0],22,paper,font='Liberation Mono');text(.68,4.5,12,2,'\n'.join(data[1:-1]),24,gold,font='Liberation Mono');text(.68,6.68,12,.43,data[-1],16,paper)
p.save(root/'Rookery-Game-Workflow.pptx')
