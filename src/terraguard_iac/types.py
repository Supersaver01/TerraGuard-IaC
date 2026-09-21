from typing import Any, TypeAlias
JSONValue: TypeAlias = str | int | float | bool | None | list["JSONValue"] | dict[str, "JSONValue"]
AssetRecord: TypeAlias = dict[str, Any]
