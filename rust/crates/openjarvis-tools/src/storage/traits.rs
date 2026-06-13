//! MemoryBackend trait for all storage backends.

use jarvis2_core::{Jarvis2Error, RetrievalResult};
use serde_json::Value;

pub trait MemoryBackend: Send + Sync {
    fn backend_id(&self) -> &str;
    fn store(
        &self,
        content: &str,
        source: &str,
        metadata: Option<&Value>,
    ) -> Result<String, Jarvis2Error>;
    fn retrieve(
        &self,
        query: &str,
        top_k: usize,
    ) -> Result<Vec<RetrievalResult>, Jarvis2Error>;
    fn delete(&self, doc_id: &str) -> Result<bool, Jarvis2Error>;
    fn clear(&self) -> Result<(), Jarvis2Error>;
    fn count(&self) -> Result<usize, Jarvis2Error>;
}
