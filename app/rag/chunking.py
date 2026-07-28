# """Markdown chunking utilities."""

# import re
# from dataclasses import dataclass


# HEADING_PATTERN = re.compile(r"^(#{1,6})\s+(?P<title>.+?)\s*$", re.MULTILINE)


# @dataclass(slots=True)
# class Chunk:
#     """Semantic documentation chunk."""

#     chunk_id: str
#     source: str
#     heading: str
#     text: str


# def _slugify(value: str) -> str:
#     slug = re.sub(r"[^a-zA-Z0-9]+", "_", value.strip().lower()).strip("_")
#     return slug or "root"


# def chunk_markdown(filename: str, content: str) -> list[Chunk]:
#     """Split Markdown into heading-based semantic chunks."""
#     matches = list(HEADING_PATTERN.finditer(content))
#     chunks: list[Chunk] = []

#     if not matches:
#         anchor = f"{filename}#root"
#         text = content.strip()
#         if text:
#             chunks.append(Chunk(chunk_id=anchor, source=anchor, heading="root", text=text))
#         return chunks

#     for index, match in enumerate(matches):
#         title = match.group("title").strip()
#         start = match.end()
#         end = matches[index + 1].start() if index + 1 < len(matches) else len(content)
#         body = content[start:end].strip()
#         section_text = f"{title}\n\n{body}".strip()
#         anchor = f"{filename}#{_slugify(title)}"
#         if section_text:
#             chunks.append(Chunk(chunk_id=anchor, source=anchor, heading=title, text=section_text))

#     return chunks
