
import os

from src.api_client import get_chat_completion
from src.cost_calculator import calculate_cost


def display_token_usage(response):

    usage = response.usage

    if usage is None:
        print("\nToken usage information is unavailable.")
        return None

    input_tokens = usage.prompt_tokens
    output_tokens = usage.completion_tokens
    total_tokens = usage.total_tokens

    print("\nTOKEN ANALYSIS")
    print("-" * 45)

    print(f"Input Tokens:       {input_tokens}")
    print(f"Output Tokens:      {output_tokens}")
    print(f"Total Tokens:       {total_tokens}")

    # Use the actual model returned by the API
    model = response.model or os.getenv("MODEL_NAME")

    try:
        costs = calculate_cost(
            model=model,
            input_tokens=input_tokens,
            output_tokens=output_tokens
        )

        print("\nCOST ANALYSIS")
        print("-" * 45)

        print(f"Model:              {model}")
        print(f"Input Cost:         ${costs['input_cost']:.10f}")
        print(f"Output Cost:        ${costs['output_cost']:.10f}")
        print(f"Total Estimated:    ${costs['total_cost']:.10f}")

        return costs

    except ValueError as e:
        print(f"\nCost calculation unavailable: {e}")
        return None


def update_session_stats(session_stats, usage, costs):

    session_stats["requests"] += 1

    session_stats["input_tokens"] += usage.prompt_tokens
    session_stats["output_tokens"] += usage.completion_tokens
    session_stats["total_tokens"] += usage.total_tokens

    if costs is not None:
        session_stats["total_cost"] += costs["total_cost"]


def display_session_summary(session_stats):

    print("\n" + "=" * 45)
    print("          SESSION SUMMARY")
    print("=" * 45)

    print(f"Total Requests:      {session_stats['requests']}")
    print(f"Total Input Tokens:  {session_stats['input_tokens']}")
    print(f"Total Output Tokens: {session_stats['output_tokens']}")
    print(f"Total Tokens:        {session_stats['total_tokens']}")

    print("-" * 45)

    print(
        f"Total Session Cost:  "
        f"${session_stats['total_cost']:.10f}"
    )

    print("=" * 45)


def main():

    session_stats = {
        "requests": 0,
        "input_tokens": 0,
        "output_tokens": 0,
        "total_tokens": 0,
        "total_cost": 0.0
    }

    print("=" * 45)
    print("       GEN-AI API COST ANALYZER")
    print("=" * 45)

    while True:

        prompt = input("\nEnter your prompt (or 'exit' to quit): ")

        if prompt.strip().lower() == "exit":
            break

        if not prompt.strip():
            print("Error: Prompt cannot be empty.")
            continue

        response = get_chat_completion(prompt)

        if response is None:
            continue

        answer = response.choices[0].message.content

        print("\nAI RESPONSE:")
        print("-" * 45)
        print(answer)

        if response.usage is None:
            print("\nToken usage unavailable. Request not added to statistics.")
            continue

        costs = display_token_usage(response)

        update_session_stats(
            session_stats,
            response.usage,
            costs
        )

    display_session_summary(session_stats)


if __name__ == "__main__":
    main()
