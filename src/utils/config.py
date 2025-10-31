from dynaconf import Dynaconf
settings = Dynaconf(
    envvar_prefix="DYNACONF",
    settings_files=["config/base.yaml", "config/local.yaml"],
)
