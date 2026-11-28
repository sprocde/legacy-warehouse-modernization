from pathlib import Path
import re

source = Path("sql/source/instawdbdw.sql")
output = Path("sql/ddl/01_create_tables.sql")

sql = source.read_text(encoding="utf-8")

pattern = re.compile(
    r"(CREATE TABLE\s+\[dbo\]\.\[(?P<table>[^\]]+)\]\s*\(.*?\))"
    r"\s+ON\s+\[PRIMARY\];",
    re.IGNORECASE | re.DOTALL,
)

excluded = {"sysdiagrams"}
statements = []

for match in pattern.finditer(sql):
    table = match.group("table")

    if table in excluded:
        continue

    statement = match.group(1) + ";"
    statements.append(statement)

output.write_text(
    "\n\nGO\n\n".join(statements) + "\nGO\n",
    encoding="utf-8",
)

print(f"Created: {output}")
print(f"Tables included: {len(statements)}")
print("Excluded: DimAccount (already loaded), sysdiagrams (optional)")
