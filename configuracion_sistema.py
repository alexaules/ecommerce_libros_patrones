class ConfiguracionSistema:
    __instancia = None

    def __init__(self, parametros):
        if ConfiguracionSistema.__instancia is not None:
            raise Exception("Esta clase es Singleton. Usa get_instancia().")
        self.parametros = parametros
        ConfiguracionSistema.__instancia = self

    @staticmethod
    def get_instancia(parametros=None):
        if ConfiguracionSistema.__instancia is None:
            ConfiguracionSistema(parametros or {})
        return ConfiguracionSistema.__instancia
