point_schema = {
    "type": "object",
    "properties": {
        "properties": {
            "type": "object",
            "properties": {
                "forecast": {"type": "string"},
                "forecastHourly": {"type": "string"}
            },
            "required": ["forecast"]
        }
    },
    "required": ["properties"]
}
