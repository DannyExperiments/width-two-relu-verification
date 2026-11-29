"""Rebuild the GIF and standalone viewer using a TrueType font and Pillow."""
import argparse
import json
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).parent


def data():
    stages = []
    for layer in range(9):
        folds, hinge = divmod(layer, 2)
        intervals = 2 ** (folds + hinge)
        vertices = []
        for i in range(intervals+1):
            x = i/intervals
            s = x
            for _ in range(folds):
                s = 1 - abs(2*s-1)
            h1, h2 = (2*s, max(2*s-1,0)) if hinge else (s,0)
            vertices.append([x,h1,h2])
        shadow = [[0,0],[1,0],[2,1]] if hinge else [[0,0],[1,0]]
        stages.append(dict(layer=layer, vertices=vertices, shadow=shadow,
                           intervals=intervals, pieces=len(shadow)-1))
    return stages


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--font', required=True)
    args=ap.parse_args()
    def font(n):return ImageFont.truetype(args.font,n)
    stages=data(); frames=[]
    for t in range(len(stages)*10):
        stage=stages[t//10]; layer=stage['layer']
        theta=.46+.16*math.sin(2*math.pi*t/len(stages)/10)
        def project(x,h1,h2):
            return (85+168*h1+105*math.cos(theta)*x,351-52*h1-145*h2+103*math.sin(theta)*x)
        im=Image.new('RGB',(900,480),'#f9f8f1'); pen=ImageDraw.Draw(im)
        pen.text((35,18),'A folded input, a short hidden image',fill='#173240',font=font(33))
        pen.text((36,64),f'Layer {layer}    /    '+('Two ReLUs introduce a bend' if layer%2 else 'Both branches land on the same line' if layer else 'The input lifts to a line'),fill='#365764',font=font(19))
        for i in range(5):
            pen.line([project(i/4,0,0),project(i/4,2,0)],fill='#d0d9d1',width=1)
            pen.line([project(0,i/2,0),project(1,i/2,0)],fill='#d0d9d1',width=1)
        for p,q in [((0,0,0),(1,0,0)),((0,0,0),(0,2,0)),((0,0,0),(0,0,1))]:
            pen.line([project(*p),project(*q)],fill='#66828a',width=2)
        pen.text((37,191),'h2',font=font(17),fill='#365764')
        pen.text((400,260),'h1',font=font(17),fill='#365764')
        pen.text((168,397),'input x',font=font(17),fill='#365764')
        pts=[project(*v) for v in stage['vertices']]
        pen.line(pts,fill='#177c71',width=4)
        for xx,yy in pts: pen.ellipse((xx-2,yy-2,xx+2,yy+2),fill='#177c71')
        pen.line((537,109,537,402),fill='#d0d9d1',width=1)
        pen.text((562,121),'Reachable hidden states',font=font(21),fill='#173240')
        def flat(a,b):return (580+127*a,307-112*b)
        pen.line([flat(0,1.05),flat(0,0),flat(2.08,0)],fill='#869b9e',width=2)
        pen.text((563,176),'h2',font=font(16),fill='#365764')
        pen.text((840,311),'h1',font=font(16),fill='#365764')
        pen.line([flat(a,b) for a,b in stage['shadow']],fill='#b45326',width=5)
        pen.text((563,351),f"{stage['intervals']} input interval"+('s' if stage['intervals']!=1 else ''),font=font(18),fill='#173240')
        pen.text((563,378),f"{stage['pieces']} hidden segment"+('s' if stage['pieces']!=1 else ''),font=font(18),fill='#a64c1e')
        pen.text((36,437),'Left: retain each input label.     Right: project away x and merge overlapping segments.',font=font(17),fill='#365764')
        frames.append(im)
    frames[0].save(ROOT/'guide.gif',save_all=True,append_images=frames[1:],duration=115,loop=0)
    template=(ROOT/'viewer-template.html').read_text()
    (ROOT/'explore.html').write_text(template.replace('/*STAGES*/[]',json.dumps(stages,separators=(',',':'))))

if __name__=='__main__':
    main()
