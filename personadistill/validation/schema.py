from datetime import datetime
from functools import lru_cache

from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource

from ..models import ROOT, read

checker = FormatChecker()


@checker.checks("date-time", raises=ValueError)
def zoned(value: object) -> bool:
    return (
        isinstance(value, str)
        and "T" in value
        and datetime.fromisoformat(value.replace("Z", "+00:00")).tzinfo is not None
    )


@lru_cache
def validator(name: str) -> Draft202012Validator:
    schema = read(ROOT / "schemas" / f"{name}.schema.json")
    Draft202012Validator.check_schema(schema)
    registry = Registry()
    if name == "model":
        for ref in schema["properties"].values():
            uri = ref["$ref"]
            doc = read(ROOT / "schemas" / uri.split("/")[-1])
            registry = registry.with_resource(uri, Resource.from_contents(doc))
    return Draft202012Validator(schema, format_checker=checker, registry=registry)


def check(name: str, value: object) -> None:
    error = next(validator(name).iter_errors(value), None)
    if error:
        raise ValueError(f"{name} {error.json_path}: {error.validator} {error.validator_value}")
