#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "httpx",
#     "python-dotenv",
#     "click",
# ]
# ///
"""Fetch current weather data for a location."""

import os
import sys

import click
import httpx
from dotenv import load_dotenv


@click.command()
@click.argument("location")
def current(location: str) -> None:
    """Get current weather for LOCATION (city name, zip code, or coordinates)."""
    load_dotenv()

    api_url = os.getenv("WEATHER_API_URL")
    api_key = os.getenv("WEATHER_API_KEY")

    if not api_url or not api_key:
        click.echo("Error: WEATHER_API_URL and WEATHER_API_KEY must be set in .env", err=True)
        sys.exit(1)

    response = httpx.get(
        f"https://{api_url}/current.json",
        params={"q": location},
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
    click.echo(f"\n🌡️  {cur['temp_f']}°F ({cur['temp_c']}°C) — feels like {cur['feelslike_f']}°F ({cur['feelslike_c']}°C)")
    click.echo(f"   {cur['condition']['text']}")
    click.echo(f"\n💧 Humidity: {cur['humidity']}%")
    click.echo(f"   Precipitation: {cur['precip_in']}in ({cur['precip_mm']}mm)")
    click.echo(f"\n💨 Wind: {cur['wind_mph']} mph ({cur['wind_kph']} km/h) {cur['wind_dir']}")
    click.echo(f"   Gusts: {cur['gust_mph']} mph ({cur['gust_kph']} km/h)")
    click.echo(f"\n👁️  Visibility: {cur['vis_miles']} mi ({cur['vis_km']} km)")
    click.echo(f"   Cloud cover: {cur['cloud']}%")
    click.echo(f"   UV index: {cur['uv']}")
    click.echo(f"\n🌡️  Pressure: {cur['pressure_in']}in ({cur['pressure_mb']}mb)")
    click.echo()


if __name__ == "__main__":
    current()
