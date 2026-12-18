"""Schema payloads shaped like what the gateway hands to on_schema()."""

from __future__ import annotations

from vizai_connector_gateway import SchemaColumn, SchemaForeignKey, SchemaPayload, SchemaTable


def mall_schema(connector_id: str = "c", *, schema_hash: str = "hash-1", dialect: str = "postgres") -> SchemaPayload:
    return SchemaPayload(
        connector_id=connector_id,
        instance_id="i1",
        dialect=dialect,
        schema_name="public",
        schema_hash=schema_hash,
        tables=(
            SchemaTable(
                name="malls",
                schema="public",
                kind="table",
                columns=(
                    SchemaColumn("mall_id", "integer", nullable=False),
                    SchemaColumn("name", "character varying(120)"),
                    SchemaColumn("status", "mall_status", enum_values=("open", "closed")),
                ),
                primary_key=("mall_id",),
            ),
            SchemaTable(
                name="stores",
                schema="public",
                kind="table",
                columns=(
                    SchemaColumn("store_id", "integer", nullable=False),
                    SchemaColumn("mall_id", "integer"),
                    SchemaColumn("rent", "numeric(12,2)"),
                    SchemaColumn("opened_at", "timestamp with time zone"),
                ),
                primary_key=("store_id",),
                foreign_keys=(SchemaForeignKey("mall_id", "malls", "mall_id"),),
            ),
            SchemaTable(
                name="v_mall_revenue",
                schema="public",
                kind="view",
                columns=(SchemaColumn("mall_id", "integer"), SchemaColumn("revenue", "numeric")),
            ),
        ),
        min_date="2023-01-01",
        max_date="2025-06-30",
    )


def oracle_schema(connector_id: str = "c", *, schema_hash: str = "hash-ora") -> SchemaPayload:
    return SchemaPayload(
        connector_id=connector_id,
        instance_id="i1",
        dialect="oracle",
        schema_name="SALES",
        schema_hash=schema_hash,
        tables=(
            SchemaTable(
                name="ORDERS",
                schema="SALES",
                kind="table",
                columns=(
                    SchemaColumn("ORDER_ID", "NUMBER(9)", nullable=False),
                    SchemaColumn("TOTAL", "NUMBER(12,2)"),
                    SchemaColumn("STATUS", "VARCHAR2(20)"),
                    SchemaColumn("ORDERED_AT", "TIMESTAMP(6)"),
                ),
                primary_key=("ORDER_ID",),
            ),
            SchemaTable(
                name="REGIONS",
                schema="REF",
                kind="table",
                columns=(SchemaColumn("REGION_ID", "NUMBER(4)"), SchemaColumn("NAME", "VARCHAR2(50)")),
            ),
        ),
        min_date="2024-01-01",
        max_date="2024-12-31",
    )
