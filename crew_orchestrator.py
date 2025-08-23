__import__('pysqlite3')
import sys

sys.modules['sqlite3'] = sys.modules.pop('pysqlite3')

from typing import List
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task

from dotenv import load_dotenv
load_dotenv()

import google.generativeai as genai
from google.generativeai import GenerativeModel
from crewai import LLM

# Gemini LLM setup (replace with your API key)
import streamlit as st
GEMINI_API_KEY = "AIzaSyAH2UIazI1J232N9c85x0sEOvkvJi8QWMg"
print(GEMINI_API_KEY)
genai.configure(api_key=GEMINI_API_KEY)

gemini_llm = LLM(
    model='gemini/gemini-2.5-pro',
    api_key=GEMINI_API_KEY,
    temperature=0.0  # Lower temperature for more consistent results.
)


@CrewBase
class ForexCustomerServiceCrew:
    agents_config = 'config/agents.yaml'
    tasks_config = 'config/tasks.yaml'
    
    @agent
    def customer_service_rep_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['customer_service_rep'],
            verbose=True,
            llm=gemini_llm
        )
    
    @task
    def forex_query_intake(self) -> Task: 
        return Task(
            config=self.tasks_config['forex_query_intake'],
            agent=self.customer_service_rep_agent(),
        )
    
    @agent
    def forex_research_analyst_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['forex_research_analyst'],
            verbose=True,
            llm=gemini_llm
        )
    
    @task
    def forex_market_research(self) -> Task:
        return Task(
            config=self.tasks_config['forex_market_research'],
            agent=self.forex_research_analyst_agent(),
        )
    
    @task
    def forex_rate_and_fee_check(self) -> Task:
        return Task(
            config=self.tasks_config['forex_rate_and_fee_check'],
            agent=self.customer_service_rep_agent(),
        )

    @agent
    def forex_investment_advisor_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['forex_investment_advisor'],
            verbose=True,
            llm=gemini_llm
        )

    @task
    def personalized_forex_advice(self) -> Task:
        return Task(
            config=self.tasks_config['personalized_forex_advice'],
            agent=self.forex_investment_advisor_agent(),
        )
    
    @task
    def customer_response_and_followup(self) -> Task:
        return Task(
            config=self.tasks_config['customer_response_and_followup'],
            agent=self.customer_service_rep_agent(),
        )
    
    @crew
    def crew(self) -> Crew:
        """Creates the Forex Customer Service Crew"""
        return Crew(
            agents=self.agents,  
            tasks=self.tasks, 
            process=Process.sequential,
            verbose=True,
        )