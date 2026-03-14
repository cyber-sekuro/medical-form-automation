import fitz

from app.config import PDF_TEMPLATE


def replace_placeholder_on_page(page, placeholder: str, new_text: str) -> None:
    rects = page.search_for(placeholder)
    for rect in rects:
        page.draw_rect(rect, fill=(1, 1, 1), color=(1, 1, 1))
        page.insert_text(
            (rect.x0, rect.y1 - 2),
            str(new_text),
            fontsize=11,
            color=(0, 0, 0),
        )


def clear_placeholder(page, placeholder: str) -> None:
    rects = page.search_for(placeholder)
    for rect in rects:
        page.draw_rect(rect, fill=(1, 1, 1), color=(1, 1, 1))


def draw_checkmark(page, placeholder: str) -> None:
    rects = page.search_for(placeholder)
    for rect in rects:
        page.draw_rect(rect, fill=(1, 1, 1), color=(1, 1, 1))
        page.insert_text(
            (rect.x0 + 3, rect.y1 + 1),
            "/",
            fontsize=16,
            color=(0, 0, 0),
        )


def generate_filled_pdf(output_path: str, field_map: dict, placeholders: dict) -> None:
    doc = fitz.open(str(PDF_TEMPLATE))

    for page in doc:
        for placeholder, value in field_map.items():
            if placeholder.startswith("<<") and placeholder.endswith(">>"):
                replace_placeholder_on_page(page, placeholder, value)

        sex_value = field_map.get("Sex", "").strip().lower()

        clear_placeholder(page, placeholders["male"])
        clear_placeholder(page, placeholders["female"])

        if sex_value == "male":
            draw_checkmark(page, placeholders["male"])
        elif sex_value == "female":
            draw_checkmark(page, placeholders["female"])

    doc.save(output_path)
    doc.close()