from pydantic import BaseModel, ConfigDict
from app.logger import get_logger

logger = get_logger(__name__)


def _to_camel(string: str) -> str:
    parts = string.split("_")
    return parts[0] + "".join(word.capitalize() for word in parts[1:])


class SchemaBase(BaseModel):
    model_config = ConfigDict(
        from_attributes=True,
        populate_by_name=True,
        alias_generator=_to_camel,
    )


def log_validation_error(field: str, value: object, message: str) -> None:
    logger.error("Validation error on %s=%r: %s", field, value, message)
