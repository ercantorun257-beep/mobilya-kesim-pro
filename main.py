# -*- coding: utf-8 -*-
"""
Mobilya Kesim & Dolap Tasarım - Pydroid 3
Görsel Kivy arayüzü, canlı 2D ön görünüş + 3D perspektif önizleme,
kesim listesi ve A4 PDF/PNG çıktı.
Kurulum: Pydroid 3 -> Pip: kivy pillow reportlab
"""
import os, math, textwrap
from datetime import datetime

from kivy.app import App
from kivy.lang import Builder
from kivy.metrics import dp
from kivy.properties import StringProperty, NumericProperty, ListProperty
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.widget import Widget
from kivy.graphics import Color, Line, Rectangle, RoundedRectangle
from kivy.core.window import Window

try:
    from PIL import Image, ImageDraw, ImageFont
    from reportlab.lib.pagesizes import A4
    from reportlab.pdfgen import canvas
    from reportlab.lib.utils import ImageReader
    EXPORT_OK = True
except Exception:
    EXPORT_OK = False

KV = r"""
#:import dp kivy.metrics.dp
<SectionLabel@Label>:
    size_hint_y: None
    height: dp(30)
    color: .12,.18,.25,1
    bold: True
    halign: 'left'
    text_size: self.size
    valign: 'middle'
    font_size: '15sp'
<Field@TextInput>:
    size_hint_y: None
    height: dp(42)
    multiline: False
    padding: [dp(10), dp(10), dp(10), dp(8)]
    background_normal: ''
    background_active: ''
    background_color: .96,.97,.98,1
    foreground_color: .12,.16,.2,1
    cursor_color: .1,.35,.65,1
    font_size: '14sp'
<MainUI>:
    orientation: 'vertical'
    padding: dp(12)
    spacing: dp(8)
    canvas.before:
        Color:
            rgba: .94,.96,.98,1
        Rectangle:
            pos: self.pos
            size: self.size
    BoxLayout:
        size_hint_y: None
        height: dp(48)
        Label:
            text: 'MOBİLYA TASARIM & KESİM'
            color: .08,.18,.3,1
            bold: True
            font_size: '19sp'
            halign: 'left'
            text_size: self.size
            valign: 'middle'
        Label:
            text: 'PRO'
            size_hint_x: None
            width: dp(48)
            color: 1,1,1,1
            bold: True
            canvas.before:
                Color:
                    rgba: .12,.38,.65,1
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [dp(8)]
    ScrollView:
        do_scroll_x: False
        GridLayout:
            cols: 1
            size_hint_y: None
            height: self.minimum_height
            spacing: dp(10)
            padding: [0,0,0,dp(10)]
            BoxLayout:
                orientation: 'vertical'
                size_hint_y: None
                height: dp(190)
                padding: dp(8)
                spacing: dp(4)
                canvas.before:
                    Color:
                        rgba: 1,1,1,1
                    RoundedRectangle:
                        pos: self.pos
                        size: self.size
                        radius: [dp(10)]
                Label:
                    text: 'CANLI DOLAP ÖNİZLEME'
                    size_hint_y: None
                    height: dp(25)
                    color: .12,.2,.3,1
                    bold: True
                    halign: 'left'
                    text_size: self.size
                Preview:
                    id: preview
                    size_hint_y: 1
            BoxLayout:
                size_hint_y: None
                height: dp(38)
                spacing: dp(8)
                Button:
                    text: '2D ÖN GÖRÜNÜŞ'
                    background_normal: ''
                    background_color: .12,.38,.65,1
                    on_release: root.set_view('2d')
                Button:
                    text: '3D PERSPEKTİF'
                    background_normal: ''
                    background_color: .16,.48,.42,1
                    on_release: root.set_view('3d')
            BoxLayout:
                orientation: 'vertical'
                size_hint_y: None
                height: dp(205)
                padding: dp(10)
                spacing: dp(6)
                canvas.before:
                    Color:
                        rgba: 1,1,1,1
                    RoundedRectangle:
                        pos: self.pos
                        size: self.size
                        radius: [dp(10)]
                SectionLabel:
                    text: 'MÜŞTERİ / MALZEME'
                GridLayout:
                    cols: 2
                    spacing: dp(6)
                    size_hint_y: None
                    height: dp(130)
                    Field:
                        id: customer
                        text: ''
                        hint_text: 'Müşteri adı'
                    Field:
                        id: phone
                        text: ''
                        hint_text: 'Telefon'
                    Field:
                        id: board
                        text: '280 x 210 cm'
                        hint_text: 'Levha ölçüsü'
                    Field:
                        id: color
                        text: 'Beyaz suntalam'
                        hint_text: 'Malzeme / renk'
                    Field:
                        id: pvc
                        text: '0.80 PVC'
                        hint_text: 'Kenar bandı'
                    Field:
                        id: back
                        text: '3 mm beyaz arkalık'
                        hint_text: 'Arkalık'
            BoxLayout:
                orientation: 'vertical'
                size_hint_y: None
                height: dp(390)
                padding: dp(10)
                spacing: dp(6)
                canvas.before:
                    Color:
                        rgba: 1,1,1,1
                    RoundedRectangle:
                        pos: self.pos
                        size: self.size
                        radius: [dp(10)]
                SectionLabel:
                    text: 'DOLAP ÖLÇÜLERİ (cm)'
                GridLayout:
                    cols: 1
                    spacing: dp(6)
                    size_hint_y: None
                    height: dp(282)
                    Field:
                        id: width
                        text: '150'
                        hint_text: 'Genişlik (cm)'
                        input_filter: 'float'
                    Field:
                        id: height
                        text: '260'
                        hint_text: 'Yükseklik (cm)'
                        input_filter: 'float'
                    Field:
                        id: depth
                        text: '60'
                        hint_text: 'Derinlik (cm)'
                        input_filter: 'float'
                    Field:
                        id: legs
                        text: '10'
                        hint_text: 'Ayak yüksekliği (cm)'
                        input_filter: 'float'
                    Field:
                        id: doors
                        text: '3'
                        hint_text: 'Kapak sayısı'
                        input_filter: 'int'
                    Field:
                        id: shelves
                        text: '2'
                        hint_text: 'Raf sayısı'
                        input_filter: 'int'
                Label:
                    text: 'Ölçüleri değiştirdikçe dolap çizimi güncellenir.'
                    color: .35,.4,.45,1
                    font_size: '12sp'
                    size_hint_y: None
                    height: dp(20)
            BoxLayout:
                orientation: 'vertical'
                size_hint_y: None
                height: dp(185)
                padding: dp(10)
                spacing: dp(6)
                canvas.before:
                    Color:
                        rgba: 1,1,1,1
                    RoundedRectangle:
                        pos: self.pos
                        size: self.size
                        radius: [dp(10)]
                SectionLabel:
                    text: 'KESİM LİSTESİ'
                TextInput:
                    id: cuts
                    text: ''
                    size_hint_y: None
                    height: dp(105)
                    multiline: True
                    readonly: True
                    background_normal: ''
                    background_color: .96,.97,.98,1
                    foreground_color: .12,.16,.2,1
                    padding: dp(8)
            BoxLayout:
                size_hint_y: None
                height: dp(48)
                spacing: dp(8)
                Button:
                    text: 'ÖNİZLEMEYİ YENİLE'
                    background_normal: ''
                    background_color: .25,.35,.45,1
                    on_release: root.refresh_preview()
                Button:
                    text: 'A4 PDF + PNG OLUŞTUR'
                    background_normal: ''
                    background_color: .12,.38,.65,1
                    on_release: root.export_files()
            Label:
                id: status
                text: 'Çıktı dosyaları Pydroid3 klasörüne kaydedilir.'
                color: .2,.3,.4,1
                size_hint_y: None
                height: dp(30)
                font_size: '12sp'
"""

class Preview(Widget):
    view = StringProperty('2d')
    cab_width = NumericProperty(150)
    cab_height = NumericProperty(260)
    cab_depth = NumericProperty(60)
    doors = NumericProperty(3)
    shelves = NumericProperty(2)
    legs = NumericProperty(10)

    def on_size(self, *args): self.draw()
    def on_view(self, *args): self.draw()
    def on_cab_width(self,*a): self.draw()
    def on_cab_height(self,*a): self.draw()
    def on_cab_depth(self,*a): self.draw()
    def on_doors(self,*a): self.draw()
    def on_shelves(self,*a): self.draw()
    def on_legs(self,*a): self.draw()

    def draw(self):
        self.canvas.clear()
        if self.width < 10 or self.height < 10: return
        with self.canvas:
            Color(.985,.99,1,1); Rectangle(pos=self.pos,size=self.size)
            x,y=self.x,self.y
            w,h=self.width,self.height
            scale=min((w*.58)/max(self.cab_width,1),(h*.76)/max(self.cab_height+self.legs,1))
            cw=self.cab_width*scale; ch=self.cab_height*scale; leg=self.legs*scale
            if self.view=='2d':
                left=x+(w-cw)/2; bottom=y+(h-ch-leg)/2+leg
                Color(.22,.27,.32,1); Line(rectangle=(left,bottom,cw,ch),width=1.5)
                Color(.91,.92,.93,1); Rectangle(pos=(left,bottom),size=(cw,ch))
                n=max(1,int(self.doors)); dw=cw/n
                for i in range(n):
                    Color(.72,.76,.8,1); Line(rectangle=(left+i*dw,bottom,dw,ch),width=1)
                    handle_x = left + (i + (0.90 if i % 2 == 0 else 0.10))*dw
                    Color(.3,.34,.38,1); Line(points=[handle_x,bottom+ch*.48,handle_x,bottom+ch*.55],width=2)
                for i in range(1,max(1,int(self.shelves))+1):
                    sy=bottom+ch*i/(max(1,int(self.shelves))+1)
                    Color(.55,.59,.63,1); Line(points=[left+2,sy,left+cw-2,sy],width=1)
                Color(.18,.2,.23,1)
                for lx in (left+cw*.12,left+cw*.88):
                    Rectangle(pos=(lx,bottom-leg),size=(max(3,scale*3),leg))
                Color(.15,.2,.25,1); Line(points=[left,bottom+ch+8,left+cw,bottom+ch+8],width=1)
            else:
                # Basit izometrik/perspektif görünüş
                left=x+(w-cw*.9)/2-cw*.08; bottom=y+(h-ch*.82-leg)/2+leg
                dx=cw*.22; dy=ch*.10
                Color(.78,.81,.84,1)
                # üst ve yan yüz
                from kivy.graphics import Triangle
                Triangle(points=[left,bottom+ch,left+cw,bottom+ch,left+cw+dx,bottom+ch+dy,left+dx,bottom+ch+dy])
                Color(.68,.72,.76,1)
                Triangle(points=[left+cw,bottom,left+cw+dx,bottom+dy,left+cw+dx,bottom+ch+dy,left+cw,bottom+ch])
                Color(.92,.93,.94,1); Rectangle(pos=(left,bottom),size=(cw,ch))
                Color(.22,.27,.32,1); Line(rectangle=(left,bottom,cw,ch),width=1.3)
                n=max(1,int(self.doors)); dw=cw/n
                for i in range(1,n):
                    Color(.55,.59,.63,1); Line(points=[left+i*dw,bottom,left+i*dw,bottom+ch],width=1)
                for i in range(n):
                    handle_x = left + (i + (0.90 if i % 2 == 0 else 0.10))*dw
                    Color(.25,.29,.33,1); Line(points=[handle_x,bottom+ch*.48,handle_x,bottom+ch*.55],width=2)
                Color(.18,.2,.23,1)
                for lx in (left+cw*.12,left+cw*.88):
                    Rectangle(pos=(lx,bottom-leg),size=(max(3,scale*3),leg))
            Color(.12,.18,.25,1)
            # dimensions labels
            from kivy.uix.label import Label
        # Labels are rendered by app overlay? Draw simple lines only for robust preview.

class MainUI(BoxLayout):
    mode=StringProperty('2d')
    THICKNESS = 1.8       # 18 mm MDFLAM, cm
    DOOR_GAP = 0.2        # 2 mm kapak aralığı, cm
    BACK_THICKNESS = 0.3  # 3 mm arkalık, cm

    def on_kv_post(self,*a):
        # Ölçü alanları değiştikçe kesim listesi ve önizleme otomatik yenilenir.
        for field_id in ('width','height','depth','legs','doors','shelves'):
            self.ids[field_id].bind(text=self._on_measurement_change)
        self.refresh_preview()

    def _on_measurement_change(self, *args):
        self.refresh_preview()

    def num(self, widget, default):
        try:
            value = float(widget.text.replace(',', '.'))
            return value if value > 0 else default
        except:
            return default

    def make_cut_list(self):
        W = self.num(self.ids.width, 150)
        H = self.num(self.ids.height, 260)
        D = self.num(self.ids.depth, 60)
        doors = max(1, int(self.num(self.ids.doors, 3)))
        shelves = max(0, int(float(self.ids.shelves.text or 0))) if self.ids.shelves.text.strip().isdigit() else 2

        t = self.THICKNESS
        inner_w = W - 2*t
        if inner_w <= 0 or H <= 0 or D <= 0:
            return 'Ölçüleri kontrol edin: genişlik, yükseklik ve derinlik geçerli olmalı.'

        # Gövde: iki yan, üst-alt, belirtilen sayıda sabit/ayarlı raf.
        lines = [
            'OTOMATİK KESİM LİSTESİ (cm)',
            '18 mm MDFLAM gövde',
            f'Yan panel: {H:.1f} x {D:.1f} = 2 adet',
            f'Üst tabla: {inner_w:.1f} x {D:.1f} = 1 adet',
            f'Alt tabla: {inner_w:.1f} x {D:.1f} = 1 adet'
        ]
        if shelves:
            lines.append(f'Raf: {inner_w:.1f} x {D- self.BACK_THICKNESS:.1f} = {shelves} adet')

        # Kapaklar: eşit bölünmüş, her kapakta 2 mm derz varsayımı.
        door_width = (W - (doors + 1)*self.DOOR_GAP) / doors
        door_height = H - 0.4
        if door_width > 0 and door_height > 0:
            lines += [
                '',
                'KAPAKLAR (18 mm MDFLAM)',
                f'Kapak: {door_height:.1f} x {door_width:.1f} = {doors} adet',
                '',
                'ARKALIK (3 mm)',
                f'Arkalık: {W:.1f} x {H:.1f} = 1 adet',
                '',
                'NOT: Ölçüler cm. Kapaklarda çevresel 2 mm boşluk varsayılmıştır.',
                'Kesimden önce menteşe, arkalık kanalı ve montaj paylarını kontrol edin.'
            ]
        else:
            lines.append('Kapak ölçüsü hesaplanamadı; kapak sayısını kontrol edin.')
        return '\n'.join(lines)

    def refresh_preview(self):
        p=self.ids.preview
        p.view=self.mode
        p.cab_width=self.num(self.ids.width,150)
        p.cab_height=self.num(self.ids.height,260)
        p.cab_depth=self.num(self.ids.depth,60)
        p.legs=self.num(self.ids.legs,10)
        p.doors=self.num(self.ids.doors,3)
        p.shelves=self.num(self.ids.shelves,2)
        self.ids.cuts.text = self.make_cut_list()
        self.ids.status.text='Ölçüler ve otomatik kesim listesi güncellendi.'
    def set_view(self, v):
        self.mode=v; self.refresh_preview()
    def export_files(self):
        if not EXPORT_OK:
            self.ids.status.text='PDF/PNG için Pillow ve ReportLab kurun.'
            return
        try:
            out='/storage/emulated/0/Download'
            os.makedirs(out,exist_ok=True)
            customer=self.ids.customer.text.strip()
            phone=self.ids.phone.text.strip()
            board=self.ids.board.text.strip()
            material=self.ids.color.text.strip()
            pvc=self.ids.pvc.text.strip()
            back=self.ids.back.text.strip()
            W=self.num(self.ids.width,150); H=self.num(self.ids.height,260)
            D=self.num(self.ids.depth,60); L=self.num(self.ids.legs,10)
            doors=int(self.num(self.ids.doors,3)); shelves=int(self.num(self.ids.shelves,2))
            cuts=self.ids.cuts.text.strip()
            stamp=datetime.now().strftime('%Y%m%d_%H%M')
            base=os.path.join(out,'Mobilya_Kesim_'+stamp)
            img=Image.new('RGB',(1600,2260),'white'); dr=ImageDraw.Draw(img)
            try: font=ImageFont.truetype('/system/fonts/Roboto-Regular.ttf',30); bold=ImageFont.truetype('/system/fonts/Roboto-Bold.ttf',38)
            except: font=ImageFont.load_default(); bold=font
            dr.text((90,65),'MOBİLYA TASARIM & KESİM FORMU',font=bold,fill='#17324d')
            dr.line((90,125,1510,125),fill='#17324d',width=4)
            dr.text((90,160),f'Müşteri: {customer}',font=font,fill='black')
            dr.text((90,210),f'Telefon: {phone}',font=font,fill='black')
            dr.text((90,260),f'Malzeme: {board}  |  {material}',font=font,fill='black')
            dr.text((90,310),f'Kenar: {pvc}  |  Arkalık: {back}',font=font,fill='black')
            # Cabinet front drawing
            bx,by,bw,bh=300,430,900,950
            dr.text((90,385),'DOLAP TEKNİK GÖRÜNÜŞÜ',font=bold,fill='#17324d')
            dr.rectangle((bx,by,bx+bw,by+bh),outline='#273746',width=5,fill='#f4f5f6')
            for i in range(1,max(1,doors)):
                xx=bx+bw*i/doors; dr.line((xx,by,xx,by+bh),fill='#778899',width=4)
            for i in range(1,shelves+1):
                yy=by+bh*i/(shelves+1); dr.line((bx+5,yy,bx+bw-5,yy),fill='#87939d',width=4)
            for i in range(doors):
                xx=bx+bw*(i+(0.90 if i % 2 == 0 else 0.10))/doors
                dr.line((xx,by+bh*.48,xx,by+bh*.55),fill='#303840',width=8)
            dr.text((bx,by+bh+25),f'{W:g} cm genişlik',font=font,fill='black')
            dr.text((bx+bw+20,by+bh/2),f'{H:g} cm',font=font,fill='black')
            dr.text((90,1530),f'Ölçüler: {W:g} x {H:g} x {D:g} cm   |   Ayak: {L:g} cm',font=font,fill='black')
            dr.text((90,1610),'KESİM LİSTESİ',font=bold,fill='#17324d')
            yy=1670
            for line in cuts.splitlines():
                for sub in textwrap.wrap(line,70):
                    dr.text((100,yy),sub,font=font,fill='#202830'); yy+=48
            dr.text((90,2110),'Ölçüler cm cinsindendir. Üretim öncesi ölçü ve adetleri kontrol ediniz.',font=font,fill='#a12b2b')
            png=base+'.png'; pdf=base+'.pdf'
            img.save(png)
            c=canvas.Canvas(pdf,pagesize=A4)
            pw,ph=A4; c.drawImage(ImageReader(img),20,20,width=pw-40,height=ph-40,preserveAspectRatio=True,anchor='c')
            c.save()
            self.ids.status.text='Kaydedildi: Download klasöründe PDF ve PNG hazır.'
        except Exception as e:
            self.ids.status.text='Çıktı hatası: '+str(e)

class FurnitureApp(App):
    def build(self):
        Window.clearcolor=(.94,.96,.98,1)
        Builder.load_string(KV)
        return MainUI()

if __name__=='__main__':
    FurnitureApp().run()
