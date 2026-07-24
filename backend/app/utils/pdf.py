from dataclasses import dataclass
from textwrap import wrap


@dataclass(frozen=True)
class PdfDocument:
    title: str
    lines: list[str]


def render_text_pdf(document: PdfDocument) -> bytes:
    page_width = 612
    page_height = 792
    margin_x = 48
    start_y = 744
    line_height = 14
    lines_per_page = 48

    wrapped_lines: list[str] = []
    for line in document.lines:
        clean_line = _normalize_pdf_text(line)
        if not clean_line:
            wrapped_lines.append("")
            continue
        wrapped = wrap(clean_line, width=92, break_long_words=True, replace_whitespace=False)
        wrapped_lines.extend(wrapped or [""])

    pages = [wrapped_lines[index : index + lines_per_page] for index in range(0, len(wrapped_lines), lines_per_page)] or [[]]
    objects: list[tuple[int, bytes]] = []
    page_ids = list(range(4, 4 + len(pages)))
    content_ids = list(range(4 + len(pages), 4 + (2 * len(pages))))

    objects.append((1, b"<< /Type /Catalog /Pages 2 0 R >>"))
    kids = " ".join(f"{page_id} 0 R" for page_id in page_ids)
    objects.append((2, f"<< /Type /Pages /Kids [{kids}] /Count {len(page_ids)} >>".encode("ascii")))
    objects.append((3, b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>"))

    for page_id, content_id in zip(page_ids, content_ids):
        page = (
            f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {page_width} {page_height}] "
            f"/Resources << /Font << /F1 3 0 R >> >> /Contents {content_id} 0 R >>"
        )
        objects.append((page_id, page.encode("ascii")))

    for content_id, page_lines in zip(content_ids, pages):
        stream = _page_stream(page_lines, margin_x, start_y, line_height)
        objects.append((content_id, b"<< /Length " + str(len(stream)).encode("ascii") + b" >>\nstream\n" + stream + b"\nendstream"))

    return _build_pdf(objects)


def _page_stream(lines: list[str], x: int, y: int, line_height: int) -> bytes:
    commands = [f"BT /F1 11 Tf {line_height} TL {x} {y} Td".encode("ascii")]
    for line in lines:
        commands.append(f"({_escape_pdf_string(line)}) Tj T*".encode("ascii"))
    commands.append(b"ET")
    return b"\n".join(commands)


def _build_pdf(objects: list[tuple[int, bytes]]) -> bytes:
    output = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
    offsets = [0] * (max(object_id for object_id, _ in objects) + 1)

    for object_id, body in sorted(objects, key=lambda item: item[0]):
        offsets[object_id] = len(output)
        output.extend(f"{object_id} 0 obj\n".encode("ascii"))
        output.extend(body)
        output.extend(b"\nendobj\n")

    xref_position = len(output)
    output.extend(f"xref\n0 {len(offsets)}\n".encode("ascii"))
    output.extend(b"0000000000 65535 f \n")
    for offset in offsets[1:]:
        output.extend(f"{offset:010d} 00000 n \n".encode("ascii"))
    output.extend(
        (
            "trailer\n"
            f"<< /Size {len(offsets)} /Root 1 0 R >>\n"
            "startxref\n"
            f"{xref_position}\n"
            "%%EOF\n"
        ).encode("ascii")
    )
    return bytes(output)


def _escape_pdf_string(value: str) -> str:
    return value.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


def _normalize_pdf_text(value: str) -> str:
    return value.encode("latin-1", errors="replace").decode("latin-1")
