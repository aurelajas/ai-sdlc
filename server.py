"""Stateless MCP catalog, hosted with authentication at the transport/host."""
from fastmcp import FastMCP
import catalog

mcp = FastMCP("AI-SDLC")
@mcp.tool
def list_skills() -> list[dict]:
    """Discover the shared SDLC skills."""
    return catalog.list_skills()

@mcp.tool
def get_skill(name: str) -> str:
    """Retrieve a complete named skill; start with sdlc-orchestrator."""
    return catalog.get_skill(name)

@mcp.tool
def list_agents() -> list[dict]:
    """Discover portable specialist role definitions."""
    return catalog.list_agents()

@mcp.tool
def get_agent(name: str) -> str:
    """Retrieve role responsibilities and boundaries."""
    return catalog.get_agent(name)

@mcp.tool
def list_loops() -> list[dict]:
    """Discover the six versioned lifecycle loop definitions."""
    return catalog.list_loops()

@mcp.tool
def get_loop(name: str) -> dict:
    """Retrieve ordered steps, validators, approvals and transitions."""
    return catalog.get_loop(name)

@mcp.tool
def get_template(name: str) -> str:
    """Retrieve a Markdown artifact template or state JSON template."""
    return catalog.get_template(name)

@mcp.tool
def get_standard(name: str) -> str:
    """Retrieve engineering or workflow standard."""
    return catalog.get_standard(name)

@mcp.tool
def get_model_policy() -> dict:
    """Retrieve advisory provider-independent model profiles."""
    return catalog.get_model_policy()

@mcp.tool
def get_workflow_contract() -> str:
    """Retrieve local state, evidence and validation contracts."""
    return catalog.get_workflow_contract()

@mcp.tool
def get_local_validator() -> str:
    """Return local validator source for review and local installation; does not execute it."""
    return catalog.get_local_validator()

@mcp.tool
def get_catalog_version() -> str:
    """Return the catalog release identifier."""
    return catalog.VERSION

@mcp.prompt
def start_sdlc() -> str:
    """Start or resume the guided AI-SDLC workflow."""
    return catalog.get_skill("sdlc-orchestrator")

if __name__ == "__main__":
    mcp.run(transport="stdio")
