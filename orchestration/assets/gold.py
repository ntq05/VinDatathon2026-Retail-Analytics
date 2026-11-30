from dagster_dbt import dbt_assets, DbtCliResource
from orchestration.assets.silver import dbt_project

@dbt_assets(
    manifest = dbt_project.manifest_path,
    select = "marts"
)
def gold_assets(context, dbt: DbtCliResource):
    yield from dbt.cli(
        ["build"],
        context = context
    ).stream()