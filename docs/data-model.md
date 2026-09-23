# Data Model

An asset is a JSON object with `id`, `type`, `name` and `attributes`. Findings contain `rule_id`, `severity`, `title`, `description`, `asset_id`, `evidence` and `remediation`. Scan results include a timestamp, scanned asset count and ordered findings. Unknown fields are preserved in attributes but are not trusted as executable instructions.
