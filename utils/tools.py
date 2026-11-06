from __future__ import annotations


def tool(
    name: str,
    description: str,
    properties: dict[str, dict],
    required: list[str] | None = None,
) -> dict:
    """Build an Anthropic tool definition dict."""
    return {
        "name": name,
        "description": description,
        "input_schema": {
            "type": "object",
            "properties": properties,
            "required": required if required is not None else list(properties),
        },
    }


def string_prop(description: str) -> dict:
    return {"type": "string", "description": description}


def number_prop(description: str) -> dict:
    return {"type": "number", "description": description}


def boolean_prop(description: str) -> dict:
    return {"type": "boolean", "description": description}
