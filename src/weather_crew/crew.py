from typing import List

from crewai import Agent, Crew, Process, Task
from crewai.agents.agent_builder.base_agent import BaseAgent
from crewai.project import CrewBase, agent, crew, task

from weather_crew.tools.custom_tool import WeatherTool

# If you want to run a snippet of code before or after the crew starts,
# you can use the @before_kickoff and @after_kickoff decorators
# https://docs.crewai.com/concepts/crews#example-crew-class-with-decorators


@CrewBase
class WeatherCrew:
    """WeatherCrew crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    @agent
    def weather_forecaster(self) -> Agent:
        return Agent(
            config=self.agents_config["weather_forecaster"],  # type: ignore[index]
            verbose=True,
            tools=[WeatherTool()],
        )

    @task
    def weather_task(self) -> Task:
        return Task(
            config=self.tasks_config["weather_task"],  # type: ignore[index]
        )

    @crew
    def crew(self) -> Crew:
        """Creates the WeatherCrew crew"""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )
