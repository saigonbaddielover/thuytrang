"""Shared file types and immutable-source safety for document workflows."""
from pathlib import Path

IMAGE_EXTENSIONS = frozenset({'.jpg', '.jpeg', '.png', '.webp', '.bmp', '.tif', '.tiff', '.gif'})
DOCUMENT_EXTENSIONS = frozenset({'.docx', '.pdf', '.md'})
SUPPORTED_EXTENSIONS = DOCUMENT_EXTENSIONS | IMAGE_EXTENSIONS
# XLSX is intentionally not yet processed.

def check_output(output, *sources, force=False):
    output = Path(output).resolve()
    if 'original' in (part.casefold() for part in output.parts):
        raise ValueError(f'Cannot write into immutable original/: {output}')
    if any(output == Path(source).resolve() for source in sources):
        raise ValueError(f'Output must differ from source: {output}')
    if output.exists() and not force:
        raise FileExistsError(f'Output exists; pass --force: {output}')
    return output
