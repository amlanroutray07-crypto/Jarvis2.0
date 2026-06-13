"""Storage primitive — persistent searchable storage."""

from __future__ import annotations

# Always-available backend
import jarvis2.tools.storage.sqlite  # noqa: F401

# Optional backends — import to trigger registration
try:
    import jarvis2.tools.storage.bm25  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.tools.storage.faiss_backend  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.tools.storage.colbert_backend  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.tools.storage.hybrid  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.tools.storage.dense  # noqa: F401
except ImportError:
    pass

from jarvis2.tools.storage._stubs import MemoryBackend, RetrievalResult
from jarvis2.tools.storage.chunking import Chunk, ChunkConfig, chunk_text
from jarvis2.tools.storage.context import ContextConfig, inject_context
from jarvis2.tools.storage.ingest import ingest_path, read_document

__all__ = [
    "Chunk",
    "ChunkConfig",
    "ContextConfig",
    "MemoryBackend",
    "RetrievalResult",
    "chunk_text",
    "inject_context",
    "ingest_path",
    "read_document",
]
