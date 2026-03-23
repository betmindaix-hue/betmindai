class ModelRegistryService:

    _version = 1

    @staticmethod
    def get_model_version():
        return f"v{ModelRegistryService._version}"

    @staticmethod
    def update_version():
        ModelRegistryService._version += 1
        print(f"🚀 Model version updated → v{ModelRegistryService._version}")