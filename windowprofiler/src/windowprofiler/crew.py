from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task

@CrewBase
class Windowprofiler():
    """Windowprofiler crew"""

    agents_config = 'config/agents.yaml'
    tasks_config = 'config/tasks.yaml'
    
    @agent
    def coder(self) -> Agent:
        return Agent(
            config=self.agents_config['coder'],
            verbose=True,
            allow_code_execution=True,
            code_execution_mode='safe',
            max_execution_time=30,
            max_entry_limit=3
        )

    @task
    def research_task(self) -> Task:
        return Task(
            config=self.tasks_config['coder_task'],
        )

    @crew
    def crew(self) -> Crew:
        """Creates the Windowprofiler crew"""

        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
        )
