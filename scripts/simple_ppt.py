"""Minimal white PowerPoint layout and embedded-video helpers."""
from pathlib import Path
import subprocess
import uuid
import zipfile
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

BLACK = RGBColor(25, 25, 25)
GREY = RGBColor(95, 95, 95)

class SimpleDeck:
    def __init__(self, *, footer='', work_dir):
        self.presentation = Presentation()
        self.presentation.slide_width = Inches(13.333)
        self.presentation.slide_height = Inches(7.5)
        self.footer = footer
        self.work_dir = Path(work_dir)
        self.work_dir.mkdir(parents=True, exist_ok=True)

    def text(self,s,x,y,w,h,txt,size=20,bold=False,color=BLACK):
        box=s.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h))
        tf=box.text_frame; tf.word_wrap=True
        tf.margin_left=tf.margin_right=Inches(.03)
        tf.margin_top=tf.margin_bottom=Inches(.025)
        for n,line in enumerate(txt.split('\n')):
            p=tf.paragraphs[0] if n==0 else tf.add_paragraph(); p.text=line
            p.font.name='Arial'; p.font.size=Pt(size); p.font.bold=bold; p.font.color.rgb=color
            p.space_after=Pt(5)
        return box

    def slide(self,title):
        s=self.presentation.slides.add_slide(self.presentation.slide_layouts[6]); s.background.fill.solid(); s.background.fill.fore_color.rgb=RGBColor(255,255,255)
        self.text(s,.5,.25,12.3,.65,title,29,True)
        self.text(s,.5,7.15,11,.2,self.footer,10,color=GREY)
        self.text(s,12.25,7.12,.6,.25,str(len(self.presentation.slides)),11,color=GREY)
        return s

    def pic(self,s,path,x,y,w,h):
        iw,ih=Image.open(path).size; k=min(w/iw,h/ih); ww,hh=iw*k,ih*k
        return s.shapes.add_picture(str(path),Inches(x+(w-ww)/2),Inches(y+(h-hh)/2),width=Inches(ww),height=Inches(hh))

    def movie(self,s,path,x,y,w,h,label):
        path=Path(path)
        if not path.is_file():
            raise FileNotFoundError(path)
        poster=self.work_dir/(uuid.uuid4().hex+'.png')
        subprocess.run(['ffmpeg','-loglevel','error','-y','-ss','0','-i',str(path),'-frames:v','1',str(poster)],check=True)
        iw,ih=Image.open(poster).size; k=min(w/iw,h/ih); ww,hh=iw*k,ih*k
        s.shapes.add_movie(str(path),Inches(x+(w-ww)/2),Inches(y+(h-hh)/2),Inches(ww),Inches(hh),poster_frame_image=str(poster),mime_type='video/mp4')
        self.text(s,x,y+h+.03,w,.32,label,14)
        return str(path)

    def table(self,s,x,y,w,h,rows,widths=None,size=16):
        t=s.shapes.add_table(len(rows),len(rows[0]),Inches(x),Inches(y),Inches(w),Inches(h)).table
        if widths:
            for col,v in zip(t.columns,widths): col.width=Inches(v)
        for i,row in enumerate(rows):
            for j,v in enumerate(row):
                c=t.cell(i,j); c.text=str(v); c.fill.solid(); c.fill.fore_color.rgb=RGBColor(240,240,240) if i==0 else RGBColor(255,255,255)
                c.margin_left=Inches(.08); c.margin_top=Inches(.05)
                for p in c.text_frame.paragraphs:
                    p.font.name='Arial'; p.font.size=Pt(size); p.font.bold=i==0;p.font.color.rgb=BLACK
        return t

    def save(self, path, *, expected_videos=None):
        pres = self.presentation
        movie_count = 0
        for index, slide in enumerate(pres.slides, 1):
            for shape in slide.shapes:
                if (shape.left < 0 or shape.top < 0
                        or shape.left + shape.width > pres.slide_width + 100
                        or shape.top + shape.height > pres.slide_height + 100):
                    raise ValueError(f'Slide {index}: shape outside canvas: {shape.name}')
                if shape._element.xpath('.//a:videoFile'):
                    movie_count += 1
        if expected_videos is not None and movie_count != expected_videos:
            raise ValueError(f'Expected {expected_videos} movie shapes; got {movie_count}')
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        pres.save(path)
        with zipfile.ZipFile(path) as archive:
            bad = archive.testzip()
            if bad:
                raise ValueError(f'Corrupt PPTX entry: {bad}')
        return path
