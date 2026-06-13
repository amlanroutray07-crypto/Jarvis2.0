"""Tools primitive — tool system with ABC interface and built-in tools."""

from __future__ import annotations

from jarvis2.tools._stubs import BaseTool, ToolExecutor, ToolSpec

# Import built-in tools to trigger @ToolRegistry.register() decorators.
# Each is wrapped in try/except so the package loads even before the
# individual tool modules are created.
try:
    import jarvis2.tools.calculator  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.tools.think  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.tools.retrieval  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.tools.llm_tool  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.tools.file_read  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.tools.web_search  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.tools.code_interpreter  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.tools.code_interpreter_docker  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.tools.repl  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.tools.storage_tools  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.tools.mcp_adapter  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.tools.channel_tools  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.tools.http_request  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.tools.docker_shell_exec  # noqa: F401
    import jarvis2.tools.shell_exec  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.tools.memory_manage  # noqa: F401
except ImportError:
    pass
try:
    import jarvis2.tools.user_profile_manage  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.tools.skill_manage  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.tools.file_write  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.tools.apply_patch  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.tools.git_tool  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.tools.db_query  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.tools.pdf_tool  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.tools.image_tool  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.tools.audio_tool  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.tools.knowledge_tools  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.tools.text_to_speech  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.tools.digest_collect  # noqa: F401
except ImportError:
    pass

try:
    import jarvis2.tools.browser  # noqa: F401
except ImportError:
    pass

__all__ = ["BaseTool", "ToolExecutor", "ToolSpec"]
