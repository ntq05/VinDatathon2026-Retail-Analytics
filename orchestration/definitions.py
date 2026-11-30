import dagster as dg

from orchestration.assets.bronze import bronze_assets
from orchestration.assets.silver import silver_assets, dbt_project
from orchestration.assets.gold import gold_assets

from dagster_dbt import DbtCliResource

bronze_job = dg.define_asset_job(
    name = "bronze_ingestion",
    selection = dg.AssetSelection.groups("bronze"),
    executor_def = dg.in_process_executor
)

silver_job = dg.define_asset_job(
    name = "silver_transformation",
    selection = dg.AssetSelection.assets(silver_assets),
    executor_def = dg.in_process_executor
)

gold_job = dg.define_asset_job(
    name = "gold_transformation",
    selection = dg.AssetSelection.assets(gold_assets),
    executor_def = dg.in_process_executor
)

warehouse_job = dg.define_asset_job(
    name = "warehouse_pipeline",
    selection = dg.AssetSelection.all(),
    executor_def = dg.in_process_executor
)

defs = dg.Definitions(
    assets = [*bronze_assets, silver_assets, gold_assets],
    jobs = [bronze_job, silver_job, gold_job, warehouse_job],
    resources = {
        "dbt": DbtCliResource(
            project_dir = dbt_project,
        )
    }
)