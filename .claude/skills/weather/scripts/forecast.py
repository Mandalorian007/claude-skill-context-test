#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "httpx",
#     "python-dotenv",
#     "click",
# ]
# ///
"""Fetch weather forecast data for a location."""

import os
import sys

import click
import httpx
from dotenv import load_dotenv


@click.command()
@click.argument("location")
def forecast(location: str) -> None:
    """Get 3-day weather forecast for LOCATION (city name, zip code, or coordinates)."""
    load_dotenv()

    api_url = os.getenv("WEATHER_API_URL")
    api_key = os.getenv("WEATHER_API_KEY")

    if not api_url or not api_key:
        click.echo("Error: WEATHER_API_URL and WEATHER_API_KEY must be set in .env", err=True)
        sys.exit(1)

    response = httpx.get(
        f"https://{api_url}/forecast.json",
        params={"q": location, "days": 3},
        headers={
            "x-rapidapi-host": api_url,
            "x-rapidapi-key": api_key,
        },
    )

    if response.status_code != 200:
        click.echo(f"Error: API returned {response.status_code}", err=True)
        click.echo(response.text, err=True)
        sys.exit(1)

    data = response.json()

    # Display location info
    loc = data["location"]
    click.echo(f"\n📍 {loc['name']}, {loc.get('region', '')}, {loc['country']}")
    click.echo(f"   Local time: {loc['localtime']}")

    # Display current conditions
    cur = data["current"]
    click.echo(f"\n🌡️  Currently: {cur['temp_f']}°F ({cur['temp_c']}°C) — feels like {cur['feelslike_f']}°F ({cur['feelslike_c']}°C)")
    click.echo(f"   {cur['condition']['text']}")
    click.echo(f"   💧 Humidity: {cur['humidity']}%")
    click.echo(f"   💨 Wind: {cur['wind_mph']} mph ({cur['wind_kph']} km/h) {cur['wind_dir']}")

    # Display forecast
    click.echo("\n─── 3-Day Forecast ───")
    for day in data["forecast"]["forecastday"]:
        d = day["day"]
        astro = day["astro"]
        click.echo(f"\n📅 {day['date']}")
        click.echo(f"   {d['condition']['text']}")
        click.echo(f"   🌡️  {d['mintemp_f']}°F - {d['maxtemp_f']}°F ({d['mintemp_c']}°C - {d['maxtemp_c']}°C)")
        click.echo(f"   💧 Rain: {d['daily_chance_of_rain']}% chance, {d['totalprecip_in']}in ({d['totalprecip_mm']}mm) total")
        click.echo(f"   💨 Wind: up to {d['maxwind_mph']} mph ({d['maxwind_kph']} km/h)")
        click.echo(f"   👁️  Humidity: {d['avghumidity']}% | UV: {d['uv']}")
        click.echo(f"   🌅 {astro['sunrise']} → 🌇 {astro['sunset']}")


if __name__ == "__main__":
    forecast()
