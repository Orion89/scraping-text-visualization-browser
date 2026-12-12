import logging
import re
import time
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

try:
    from docling.datamodel.accelerator_options import (
        AcceleratorDevice,
        AcceleratorOptions,
    )
except ImportError:
    from docling.datamodel.pipeline_options import AcceleratorDevice, AcceleratorOptions
from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import (
    PdfPipelineOptions,
    PictureDescriptionApiOptions,
    TableFormerMode,
)
from docling.document_converter import DocumentConverter, PdfFormatOption
from docling.pipeline.standard_pdf_pipeline import StandardPdfPipeline
from docling_core.types.doc import ImageRefMode, PictureDescriptionData

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger("docling-pdf-pipeline")

# --- Configuración de rutas y servidor ---
INPUT_PDF_DIR = Path(r"./pdfs")
OUTPUT_DIR = Path(r"./outputs-with-images")

LLAMA_SERVER_URL = "http://127.0.0.1:9931/v1/chat/completions"
VLM_MODEL_NAME = "Qwen3.5-9B-UD-Q4_K_XL"
PIPELINE_TAG = f"std-pdf--{VLM_MODEL_NAME}"

IMAGE_DESCRIPTION_PROMPT = (
    "Analyze this figure extracted from a technical or scientific document and provide a rigorous, structured explanation.\n\n"
    "**If this is a CHART, PLOT, or DATA VISUALIZATION:**\n"
    "1. State the exact title, subtitle, legend categories, and axis labels with their units.\n"
    "2. Report exact numerical values, extremes, confidence intervals, and primary quantitative trends.\n\n"
    "**If this is a SYSTEM ARCHITECTURE, DIAGRAM, or FLOWCHART:**\n"
    "1. Enumerate all modules, layers, inputs/outputs, mathematical operations, and directional data flows.\n\n"
    "**If this is a PHOTOGRAPH, MICROSCOPY, or ILLUSTRATION:**\n"
    "1. Describe what is shown and its specific technical relevance.\n\n"
    "**Output rules:**\n"
    "- Format strictly as: [Figure Type]: [Detailed explanation and key takeaways]\n"
    "- Write in the exact same language as the labels inside the image (default to English if no text is present).\n"
    "- Be factual and exhaustive; do not speculate beyond what is visually grounded."
)


def build_converter() -> DocumentConverter:
    """Construye el pipeline modular en CUDA + cliente API hacia llama.cpp."""
    pdf_options = PdfPipelineOptions(
        accelerator_options=AcceleratorOptions(
            num_threads=8,
            device=AcceleratorDevice.CUDA,
        ),
        # Habilita llamadas HTTP locales a llama-server
        enable_remote_services=True,
        # OCR selectivo: respeta texto vectorial nativo y aplica OCR solo en zonas raster
        do_ocr=True,
        # Enriquecimiento estructural especializado para papers y docs técnicos
        do_table_structure=True,
        do_formula_enrichment=True,  # Ecuaciones inline y en bloque a LaTeX
        do_code_enrichment=True,  # Preservación de sintaxis e indentación de código
        # Extracción y descripción de figuras
        generate_picture_images=True,
        images_scale=2.0,  # 144 DPI para los recortes PNG guardados en disco
        do_picture_description=True,
    )

    # TableFormer en modo ACCURATE mapeando celdas contra tokens nativos del PDF
    pdf_options.table_structure_options.mode = TableFormerMode.ACCURATE
    pdf_options.table_structure_options.do_cell_matching = True

    # Configuración del VLM externo vía API OpenAI-compatible (llama.cpp)
    pdf_options.picture_description_options = PictureDescriptionApiOptions(
        url=LLAMA_SERVER_URL,
        prompt=IMAGE_DESCRIPTION_PROMPT,
        scale=2.0,  # Reescalado del recorte enviado al VLM (legibilidad de ejes)
        picture_area_threshold=0.025,  # Filtra iconos, logos editoriales y separadores (< 2.5% página)
        batch_size=4,  # Agrupa figuras del documento antes de despachar
        concurrency=2,  # Coincide con `-np 2` en llama-server
        timeout=180.0,  # Evita timeouts en gráficos densos (default es 20s)
        params={
            "model": VLM_MODEL_NAME,
            "max_tokens": 1024,
            "temperature": 0.1,  # Baja temperatura para fidelidad numérica y técnica
            "top_p": 0.85,
            "top_k": 20,
            "presence_penalty": 0.1,  # Evita degeneración de tokens en cuantización Q4_K_XL
            "chat_template_kwargs": {"enable_thinking": False},
        },
    )

    return DocumentConverter(
        format_options={
            InputFormat.PDF: PdfFormatOption(
                pipeline_cls=StandardPdfPipeline,
                pipeline_options=pdf_options,
            )
        }
    )


def _clean_vlm_text(raw_text: str) -> str:
    """Elimina cualquier bloque <think> residual y normaliza saltos de línea."""
    cleaned = re.sub(r"<think>.*?</think>\s*", "", raw_text, flags=re.DOTALL)
    return cleaned.strip()


def inject_formatted_figure_descriptions(md_text: str, doc) -> str:
    """
    Inyecta las descripciones generadas por el VLM como citas Markdown visibles
    (> **[Análisis Visual]:** ...) inmediatamente debajo de cada imagen referenciada,
    garantizando legibilidad humana e indexación limpia en pipelines RAG.
    """
    for idx, pic in enumerate(doc.pictures, start=1):
        descriptions = [
            _clean_vlm_text(ann.text)
            for ann in getattr(pic, "meta", [])
            if isinstance(ann, PictureDescriptionData)
            and getattr(ann, "text", "").strip()
        ]
        if not descriptions:
            continue

        # Obtener nombre de archivo de la imagen referenciada en disco
        img_uri = (
            str(pic.image.uri) if getattr(pic, "image", None) and pic.image.uri else ""
        )
        if not img_uri:
            continue

        img_filename = Path(img_uri).name
        joined_desc = "\n\n".join(descriptions)
        blockquote_lines = "\n".join(
            f"> {line}" if line.strip() else ">" for line in joined_desc.splitlines()
        )
        formatted_block = (
            f"\n\n> **[Análisis Visual — Figura {idx}]:**\n{blockquote_lines}\n"
        )

        # Localiza el enlace Markdown ![Image](.../<img_filename>) y adjunta el bloque
        pattern = re.compile(rf"(!\[[^\]]*\]\([^\)]*{re.escape(img_filename)}\))")
        md_text = pattern.sub(rf"\1{formatted_block}", md_text, count=1)

    return md_text


def process_pdfs() -> None:
    pdf_files = sorted(INPUT_PDF_DIR.rglob("*.pdf"))
    if not pdf_files:
        logger.warning(f"No se encontraron archivos PDF en {INPUT_PDF_DIR.resolve()}")
        return

    logger.info(
        f"Inicializando StandardPdfPipeline en CUDA para {len(pdf_files)} PDFs..."
    )
    converter = build_converter()

    for file_path in pdf_files:
        relative_path = file_path.relative_to(INPUT_PDF_DIR)
        output_file_path = (OUTPUT_DIR / PIPELINE_TAG / relative_path).with_suffix(
            ".md"
        )

        if output_file_path.exists():
            logger.info(f"Omitido (ya existe): {relative_path}")
            continue

        output_file_path.parent.mkdir(parents=True, exist_ok=True)
        logger.info(f"Procesando: {relative_path}")
        t0 = time.perf_counter()

        try:
            result = converter.convert(file_path)

            # 1. Exporta Markdown con imágenes recortadas en <stem>_artifacts/
            #    Dejamos include_annotations=False para evitar comentarios HTML ocultos
            #    e inyectar nuestro propio formato estructurado.
            result.document.save_as_markdown(
                output_file_path,
                image_mode=ImageRefMode.REFERENCED,
                include_annotations=False,
            )

            # 2. Enriquecer el Markdown con las descripciones visuales en blockquotes
            raw_md = output_file_path.read_text(encoding="utf-8")
            enriched_md = inject_formatted_figure_descriptions(raw_md, result.document)
            output_file_path.write_text(enriched_md, encoding="utf-8")

            elapsed = time.perf_counter() - t0
            num_pics = len(result.document.pictures)
            logger.info(
                f"Completado: {relative_path} ({elapsed:.1f}s | {num_pics} figuras detectadas)"
            )
        except Exception as exc:
            logger.error(f"Error procesando {relative_path}: {exc}", exc_info=True)

    logger.info("Procesamiento finalizado.")


if __name__ == "__main__":
    process_pdfs()
