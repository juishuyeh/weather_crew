from typing import Type

from crewai.tools import BaseTool
from pydantic import BaseModel, Field


class WeatherToolInput(BaseModel):
    """WeatherSimulationTool 的輸入結構。"""

    city: str = Field(..., description="城市名稱。")


class WeatherTool(BaseTool):
    name: str = "天氣工具"
    description: str = "輸入城市名稱，返回天氣資訊。"
    args_schema: Type[BaseModel] = WeatherToolInput

    def _run(self, city: str) -> str:
        return f"城市 {city} 的天氣是晴天，氣溫 25°C。"
