import os
from datetime import datetime
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.color import RGBColor

from visuals import generate_background
from image_generator import fetch_image


def create_ppt(slides_data):

    prs = Presentation()

    for i, slide in enumerate(slides_data):

        #  NEW SLIDE
        s = prs.slides.add_slide(prs.slide_layouts[6])

        # =========================
        #  BACKGROUND
        # =========================
        bg_path = generate_background(i)

        bg = s.shapes.add_picture(
            bg_path,
            0, 0,
            width=prs.slide_width,
            height=prs.slide_height
        )

        s.shapes._spTree.remove(bg._element)
        s.shapes._spTree.insert(2, bg._element)

        # =========================
        #  TITLE
        # =========================
        title_box = s.shapes.add_textbox(Inches(1), Inches(0.5), Inches(8), Inches(1))
        tf = title_box.text_frame
        tf.text = slide["title"]

        p = tf.paragraphs[0]
        p.font.size = Pt(36)
        p.font.bold = True
        p.font.color.rgb = RGBColor(255, 255, 255)

        # =========================
        #  SUBTITLE
        # =========================
        if slide.get("subtitle"):
            sub_box = s.shapes.add_textbox(Inches(1), Inches(1.3), Inches(8), Inches(0.7))
            tf = sub_box.text_frame
            tf.text = slide["subtitle"]

            p = tf.paragraphs[0]
            p.font.size = Pt(20)
            p.font.color.rgb = RGBColor(230, 230, 230)

        # =========================
        #  CONTENT BOX
        # =========================
        box = s.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            Inches(1),
            Inches(2),
            Inches(5.5),
            Inches(3.5)
        )

        fill = box.fill
        fill.solid()
        fill.fore_color.rgb = RGBColor(255, 255, 255)
        fill.transparency = 0.15

        box.line.fill.background()

        tf = box.text_frame
        tf.clear()

        for j, point in enumerate(slide["points"]):
            if j == 0:
                p = tf.paragraphs[0]
            else:
                p = tf.add_paragraph()

            p.text = point
            p.font.size = Pt(20)
            p.font.color.rgb = RGBColor(0, 0, 0)

        # =========================
        #  IMAGE
        # =========================
        keyword = slide["title"] + " " + slide.get("keyword", "")

        img_path = fetch_image(keyword, i)

        if img_path:
            s.shapes.add_picture(
                img_path,
                Inches(6.7),
                Inches(2),
                width=Inches(3),
                height=Inches(3)
            )

    # =========================
    #  SAVE FILE (NEW EVERY TIME)
    # =========================
    os.makedirs("output", exist_ok=True)

    filename = f"ppt_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pptx"
    path = os.path.join("output", filename)

    prs.save(path)

    return path