forecast_schema = {
    "type": "object",
    "properties": {
        "properties": {
            "type": "object",
            "properties": {
                "periods": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "name": {"type": "string"},
                            "temperature": {"type": "number"},
                            "windSpeed": {"type": "string"}
                        },
                        "required": ["name", "temperature", "windSpeed"]
                    }
                }
            },
            "required": ["periods"]
        }
    },
    "required": ["properties"]
}
