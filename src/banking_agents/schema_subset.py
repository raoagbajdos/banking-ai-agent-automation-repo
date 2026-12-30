"""Portable validation of the bounded JSON Schema subset used by our skill exports.

This is not a general JSON Schema implementation. Unsupported keywords fail the
export. The developer runner uses the pinned jsonschema implementation instead.
"""

import json
import re

from .common import WorkflowError

SUPPORTED = {
    "$schema",
    "$defs",
    "$ref",
    "title",
    "description",
    "default",
    "type",
    "properties",
    "required",
    "additionalProperties",
    "items",
    "minItems",
    "maxItems",
    "uniqueItems",
    "minLength",
    "maxLength",
    "pattern",
    "const",
    "enum",
    "minimum",
    "maximum",
    "exclusiveMinimum",
    "exclusiveMaximum",
    "anyOf",
    "propertyNames",
}


def check_supported(schema):
    unknown = set(schema) - SUPPORTED
    if unknown:
        raise WorkflowError("Unsupported portable schema keywords: " + ", ".join(sorted(unknown)))
    if "$ref" in schema and not schema["$ref"].startswith("#/$defs/"):
        raise WorkflowError("Only local $defs references are supported")
    for key in ("$defs", "properties"):
        for value in schema.get(key, {}).values():
            check_supported(value)
    for key in ("items", "additionalProperties", "propertyNames"):
        if isinstance(schema.get(key), dict):
            check_supported(schema[key])
    for value in schema.get("anyOf", []):
        check_supported(value)


def validate_contract(value, schema, *, root=None, path="$"):
    root = root or schema

    def fail(detail):
        raise WorkflowError(f"{path}: {detail}")

    if "$ref" in schema:
        target = root
        for token in schema["$ref"][2:].split("/"):
            target = target[token.replace("~1", "/").replace("~0", "~")]
        validate_contract(value, target, root=root, path=path)
    if "anyOf" in schema:
        for branch in schema["anyOf"]:
            try:
                validate_contract(value, branch, root=root, path=path)
                break
            except WorkflowError:
                pass
        else:
            fail("value does not match any permitted type")

    def same(a, b):
        return json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True)

    if "const" in schema and not same(value, schema["const"]):
        fail("does not match required constant")
    if "enum" in schema and not any(same(value, item) for item in schema["enum"]):
        fail("value outside permitted enumeration")
    types = schema.get("type", [])
    if isinstance(types, str):
        types = [types]
    matches = {
        "object": isinstance(value, dict),
        "array": isinstance(value, list),
        "string": isinstance(value, str),
        "integer": isinstance(value, int) and not isinstance(value, bool),
        "number": isinstance(value, (int, float)) and not isinstance(value, bool),
        "boolean": isinstance(value, bool),
        "null": value is None,
    }
    if types and not any(matches[t] for t in types):
        fail("expected " + "/".join(types))
    if isinstance(value, dict):
        missing = set(schema.get("required", [])) - set(value)
        if missing:
            fail("missing required fields: " + ", ".join(sorted(missing)))
        props = schema.get("properties", {})
        extra = schema.get("additionalProperties", True)
        for key, child in value.items():
            if "propertyNames" in schema:
                validate_contract(
                    key, schema["propertyNames"], root=root, path=f"{path}/<property-name>"
                )
            if key in props:
                validate_contract(child, props[key], root=root, path=f"{path}/{key}")
            elif extra is False:
                fail("unexpected field " + key)
            elif isinstance(extra, dict):
                validate_contract(child, extra, root=root, path=f"{path}/{key}")
    elif isinstance(value, list):
        if len(value) < schema.get("minItems", 0) or len(value) > schema.get(
            "maxItems", len(value)
        ):
            fail("array length outside permitted bounds")
        if schema.get("uniqueItems") and len(
            {json.dumps(item, sort_keys=True) for item in value}
        ) != len(value):
            fail("array items must be unique")
        for index, child in enumerate(value):
            validate_contract(child, schema.get("items", {}), root=root, path=f"{path}/{index}")
    elif isinstance(value, str):
        if len(value) < schema.get("minLength", 0) or len(value) > schema.get(
            "maxLength", len(value)
        ):
            fail("text length outside permitted bounds")
        if "pattern" in schema and not re.search(schema["pattern"], value):
            fail("text does not match required pattern")
    elif isinstance(value, (int, float)) and not isinstance(value, bool):
        if value < schema.get("minimum", value) or value > schema.get("maximum", value):
            fail("number outside permitted bounds")
        if "exclusiveMinimum" in schema and value <= schema["exclusiveMinimum"]:
            fail("number below exclusive minimum")
        if "exclusiveMaximum" in schema and value >= schema["exclusiveMaximum"]:
            fail("number above exclusive maximum")
