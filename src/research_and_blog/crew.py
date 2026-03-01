from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List, ClassVar

@CrewBase
class ResearchAndBlogCrew():
    agents: list[BaseAgent]
    tasks: list[Task]

    #define path of config files
    agents_config: ClassVar[str] = "config/agents.yaml"
    tasks_config: ClassVar[str] = "config/tasks.yaml"


    # ============= Agents ====================
    @agent
    def report_generator(self) -> Agent:
        return Agent(
            config=self.agents_config["report_generator"]
        )
    
    @agent
    def blog_writer(self) -> Agent:
        return Agent(
            config=self.agents_config["blog_writer"]
        )
    

    # ============== Tasks ===========================
    @task
    def report_task(self) -> Task:
        return Task(
            config=self.tasks_config["report_task"]
        )

    @task
    def blog_task(self) -> Task:
        return Task(
            config=self.tasks_config["blog_writing_task"],
            output_file="blog/blog.md"
        )
    

    # ================ Crew ===============================
    @crew
    def crew(self) -> Crew:
        return Crew (
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True
        )
