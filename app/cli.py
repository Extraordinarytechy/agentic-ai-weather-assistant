from app.core import (
    generate_points_url,
    execute_curl,
    extract_forecast_url,
    summarize_weather
)


def run():
    print("Agentic AI Weather Assistant (CLI)")
    print("-----------------------------------")

    while True:
        location = input("\nEnter location (or 'exit'): ").strip()

        if location.lower() in ["exit", "quit"]:
            break

        success, points_url = generate_points_url(location)
        if not success:
            print("Error:", points_url)
            continue

        success, points_response = execute_curl(points_url)
        if not success:
            print("Error:", points_response)
            continue

        success, forecast_url = extract_forecast_url(points_response)
        if not success:
            print("Error:", forecast_url)
            continue

        success, forecast_data = execute_curl(forecast_url)
        if not success:
            print("Error:", forecast_data)
            continue

        success, summary = summarize_weather(forecast_data, location)
        if not success:
            print("Error:", summary)
            continue

        print("\n--- Forecast ---")
        print(summary)


if __name__ == "__main__":
    run()
