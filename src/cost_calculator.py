
# Prices are expressed in USD per 1 million tokens.
# Replace these illustrative values with the model's
# current official API pricing.

MODEL_PRICING = {
    "gpt-6-luna": {
        "input": 0.10,
        "output": 0.50
    }
}


def calculate_cost(model: str, input_tokens: int, output_tokens: int):

    if model not in MODEL_PRICING:
        raise ValueError(f"Pricing not configured for model: {model}")

    pricing = MODEL_PRICING[model]

    input_price = pricing["input"]
    output_price = pricing["output"]

    input_cost = (input_tokens / 1_000_000) * input_price

    output_cost = (output_tokens / 1_000_000) * output_price

    total_cost = input_cost + output_cost

    return {
        "input_cost": input_cost,
        "output_cost": output_cost,
        "total_cost": total_cost
    }
